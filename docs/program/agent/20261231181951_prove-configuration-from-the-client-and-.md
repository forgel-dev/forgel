# Agent Run: Prove configuration from the client and the broken key/endpoint explanation in declared real-terminal scenarios

- Task: `20261231181951_prove-configuration-from-the-client-and-`
- Status: `done`
- Repository: `main`
- Steps: 197
- Finished: 2027-01-01T14:15:33+00:00

## Requirements

- see the task specification below

## Acceptance Criteria

- see the task specification below

## Constraints

- see the task specification below

## Assumptions

- The client's state notice is the block that states the engine is not configured, names the missing data and lists the available commands; answers explaining that one message or command was not sent are separate dialog answers.
- The client ends the unconfigured state in the same session after the model key is accepted and draws no unconfigured notice afterwards; this was observed on the real terminal run.

## Test Removals

- none

## Context

- Window limit: 1000000 tokens (usable 800000)
- Sessions: 1
- Handoffs: 0
- Model calls: 197
- Estimated input tokens (all calls): 35974355
- Provider input/output tokens: 45862148 / 206767
- Provider cache hit/miss tokens: 45410432 / 451716
- Estimated prompt at the end: 140752 tokens
- State: not needed

## Specification (`docs/program/specs/20261231181951_prove-configuration-from-the-client-and-.md`)

# Task Spec: Prove configuration from the client and the broken key/endpoint explanation in declared real-terminal scenarios

## Document Information

| Field | Value |
|-------|-------|
| Feature | Prove configuration from the client and the broken key/endpoint explanation in declared real-terminal scenarios |
| Project | — |
| Task | `20261231181951_prove-configuration-from-the-client-and-` |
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

The configuration behaviour of this release — the unconfigured-engine state, setting a model key from the client without echo, the transition to a configured engine, the secret never leaving the engine, visible precedence of a value supplied from outside the client, reset to default, and a clear explanation when the model key and the model service address do not work together — is not yet proven on the real product stack in a real terminal. Without that proof the release could pass on unit checks while a newcomer's actual experience is broken, or while the broken-pair explanation is a generic failure. Because the same release makes a missing model key mean an unconfigured engine, the existing declared real-terminal scenarios, which run their sessions against an engine holding no model key, would also land in the unconfigured state and stop proving what they prove today.

**Outcome:** The engine's declared real-terminal verification contains two new named scenarios that drive the real installed client on a real terminal against a real engine: one proving the configuration lifecycle from an unconfigured engine to a configured one (unconfigured state, help, the explanation for free text, secret entry without echo, a message reaching the model, the secret appearing nowhere, an outside value visible as the source, the stored value visible again once the outside value is gone, a reset to default on a setting with no outside value in force), and one proving that a model key with a model service address that really answers and refuses the presented credential (or serves no model) produces the clear broken-pair explanation from a real failing model call instead of a generic failure. Both scenarios start from fully reset state, give the same outcome alone or in any order, have deterministic verifiable outcomes, and turn the check red naming the broken property on regression. The existing declared real-terminal scenarios whose sessions run against an engine holding no model key keep passing with their other checks intact.

## Product Intent

A newcomer must be able to open Forgel Code, understand at once that the engine is not configured, configure it from the client and then work with it, and get a truthful explanation when the configured model key and address do not work. Everything the owner configures is owned and validated by the engine at runtime, the client is only the interface, and secrets never leak. This task makes that promise verifiable on the real product stack rather than merely implemented, and keeps the already declared real-terminal proofs of the client valid under the new unconfigured-engine rule.

## User Experience

The owner opens the installed client in a terminal against a fresh engine. The screen says the engine is not configured, names the minimal information to set and the actions to use. The help action lists the actions the session offers and one of them works; typing free text produces a clear statement that it was not sent to the model, and the session stays usable. Through the client's settings the owner enters a model key and sees nothing typed; the client then reports the engine as configured and a normal message reaches the model and its answer appears. Nowhere on the terminal, in the answer, in the stored conversation or in the input history does the secret value appear. When a setting's effective value comes from the engine's own runtime environment rather than from the value stored through the client, the owner sees that outside source; when that value is no longer in force the stored value shows again; and resetting a stored setting that has no outside value in force returns it to its default and its source to the default. In the second scenario the owner configures a model key with a model service address that really answers the engine's request and refuses the presented credential, sends a message, and is told clearly that the key and address pair does not work and that one of the two is specified incorrectly; the session remains usable. In the rest of the declared real-terminal set the owner's sessions behave as before, because those sessions run against an engine that counts as configured.

## Roadmap

—

## Goals

- The configuration path of this release is proven on the real product stack in a real terminal, from an unconfigured engine to a configured one, including secret handling, source visibility, a value supplied from outside the client, the stored value visible again once that value is gone, and reset to default.
- The broken key-and-address explanation is proven from a real failing model call made by the engine against an address that really answers and refuses the credential or serves no model, rather than from a unit check or a canned message.
- The proof becomes a permanent part of the declared end-to-end set: deterministic, isolated, order-independent and failing with the name of the broken property on regression.
- The existing declared real-terminal scenarios that ran against an engine holding no model key keep proving what they proved, brought into line without losing or weakening any check.
- The project's end-to-end documentation describes the new proof.

## Non-Goals

- Implementing or changing the engine's settings catalog, its settings behaviour, its secret storage, its unconfigured-engine behaviour or its diagnosis of a broken key and address pair — those are delivered by the other tasks of this release.
- Implementing or changing the client's settings panel, its settings text subcommands, its settings action or its help action.
- Redesigning, weakening or deleting any existing declared scenario or unit check.
- Fixing occasional false masking of ordinary words in the client's display redaction.
- A full documentation rewrite; only the end-to-end documentation is brought into line with the new scenarios.
- Any automated check that reads a documentation file.

## User Decisions

| ID | Decision | Source |
|----|----------|--------|
| — | Configured means a model key is present; defaults or stored values for the model service address and model name are sufficient, all other settings are optional; a failing key-and-address pair must produce a clear explanation. | D-166 — owner request, Decisions section and sections 2.6 and 2.7 |
| — | The engine owns one settings catalog with validation, precedence, source visibility, restart flags and secret handling; secrets live in the engine's secret storage, are never returned, echoed or written to the transcript or input history, and setting a secret asks for its value without echo. | D-175 — owner request, sections 2.1-2.3 |
| — | An unconfigured engine (no model key) shows a clear state — not configured, the minimal data to set and which actions to use; on an unconfigured engine only the settings, help and exit actions work, any other free text receives a clear explanation that it was not sent to the model, and the client does not crash and stays usable afterwards. | D-176 — owner request, section 2.6 |
| — | The client is only the interface: it never reads or writes configuration files and never sets its own runtime environment for the engine, and every configuration read and write goes through the engine's runtime settings behaviour through the client library. | D-173 — owner request, section 2.5 and Product intent |
| — | Every end-to-end scenario has a deterministic verifiable outcome and state is fully reset between scenarios or groups with a reset cost proportionate to the goal. | D-122 — binding end-to-end rules recorded in the project instructions |
| — | Real-terminal end-to-end verification is mandatory and stub, fake-screen, recorded-transcript or simulated-input verification is never acceptance evidence. | D-019 / D-020 / D-051 — owner messages on real-terminal verification; FORGEL.md |
| — | Automated tests that read documentation files are forbidden; documentation correctness is established by review of the text. | D-123 — FORGEL.md and AGENTS.md documentation rules |
| — | The client's display-side masking stays as it is; occasional false masking of ordinary words is not part of this request. | D-170 — owner request, section 3.3 |
| — | This is one request covering the current Forgel engine repository and the Forgel Code client repository. | D-174 — owner request, opening paragraph |

## Functional Requirements

- **FR-1**: [0] A named real-terminal scenario in the engine's declared real-terminal verification drives the real installed client on a real terminal against a fresh engine holding no model key, beginning from fully reset state of its own.
- **FR-2**: [1] The scenario proves that the client shows the unconfigured state clearly: that the engine is not configured, the minimal information the owner must set, and which client actions to use.
- **FR-3**: [2] The scenario proves that on an unconfigured engine only the client's settings action, its help action and its session-ending action work; the help action lists the actions the session offers with what each does, and one of the listed actions is exercised successfully in the same session.
- **FR-4**: [3] The scenario proves that free text typed on an unconfigured engine receives a clear explanation that it was not sent to the model, that the client does not crash, and that the session stays usable afterwards because a following action or message in the same session still works.
- **FR-5**: [4] The scenario proves that setting the model key through the client's settings asks for the value without echo — no character of the typed value is drawn on the terminal — and that after a valid key is accepted the client reports the engine as configured.
- **FR-6**: [5] The scenario proves that once the engine is configured, an ordinary free-text message reaches the model and the model's answer is drawn on the terminal.
- **FR-7**: [6] The scenario proves that the secret value appears on no terminal screen drawn during the scenario, in no answer, in no stored conversation transcript and in no input history.
- **FR-8**: [7] The scenario proves that the change is a real change of the engine's own configuration state — the engine reports the new effective value and where it comes from — while the client keeps no stored copy of the value of its own and configures the engine only through the engine's own settings behaviour.
- **FR-9**: [8] The scenario proves that when a setting's effective value comes from outside the client — the engine's own runtime environment — rather than from the value stored through the client, the client shows that outside source of the effective value, distinguishable from a source that is a stored value.
- **FR-10**: [9] The scenario proves the precedence on that setting in both directions: while the outside value is in force the effective value and its shown source are the outside value, and once it is no longer in force the effective value and its shown source are the value stored through the client, or the setting's default when no value is stored.
- **FR-11**: [10] The scenario proves that resetting a stored setting from the client returns that setting's effective value and its shown source to the setting's default, on a setting that has no value in force from outside the client at the time of the reset.
- **FR-12**: [11] The scenario proves that the reset changes the engine's own configuration state — the previously stored value no longer applies — and not only what the client displays.
- **FR-13**: [12] A second named real-terminal scenario configures, from the client, a model key together with a model service address that cannot work, then triggers an ordinary model request, and proves the owner sees a clear explanation that the key and address pair does not work and that one of the two is specified incorrectly, instead of a generic model failure.
- **FR-14**: [13] The scenario obtains the non-working pair from a case the engine classifies as a broken pair: the configured address really answers the engine's model request and refuses the presented credential, or really answers that no model is served at that address; an address that refuses the connection is not used, because the engine reports that case as a generic model failure.
- **FR-15**: [14] The scenario proves that the explanation follows a real failing model call made by the engine with the configured pair: the recorded evidence shows the engine's request really reached the configured address and was really answered with that refusal, and behaviour that produces the explanation without a real failing call does not satisfy it.
- **FR-16**: [15] The scenario proves that after the explanation the client does not crash and the session remains usable, because a following action in the same session still works.
- **FR-17**: [16] Each new scenario is a named member of the declared end-to-end set, can be run on its own, and gives the same outcome alone or in any order with the other scenarios: it starts from fully reset state of its own and leaves none of its state to the next one.
- **FR-18**: [17] Each new scenario has a deterministic outcome that can be verified reliably, and on regression the check fails naming the broken property; a skipped, substituted or substitute-input path is never reported as a pass.
- **FR-19**: [18] Both scenarios exercise the real user experience: the installed client on a real terminal against a real engine through the product's own interface, with no substitute screen, recorded transcript or simulated input standing in for it. The only thing supplied from outside the product is the external model service's own answer, which the engine receives by really requesting it; the engine's own model request path and its diagnosis of a broken pair run unchanged.
- **FR-20**: [19] The existing declared real-terminal scenarios that drive a session against an engine holding no model key are brought into line with the unconfigured-engine behaviour so that each still proves what it proved before — its session runs against an engine that counts as configured where the scenario's subject is not the unconfigured state — and none of their other checks is removed or weakened; the ones this task touches individually are named in its declared end-to-end scope.
- **FR-21**: [20] The project's end-to-end documentation describes the two new scenarios, what each proves and how they are selected; its correctness is established by reading the text.

## User Stories

- As a newcomer, I want the real terminal run to prove that Forgel Code tells me the engine is not configured and exactly which actions to use, so that I can start without reading source or documentation.
- As the owner, I want the end-to-end run to prove that entering my model key shows nothing on screen and that the key never appears in answers, conversation or input history, so that I can trust my credentials stay in the engine.
- As the owner, I want the run to prove that once configured my message really reaches the model, so that 'configured' means working rather than merely declared.
- As the owner, I want the run to prove that a setting supplied from outside the client is shown as such, that the stored value shows again when that value is gone, and that a reset of a stored setting returns to its default, so that I understand what my engine is actually running with.
- As the owner, I want the run to prove that a wrong key and address pair draws a clear explanation from a real failing call, so that I know which of the two to fix instead of seeing a vague failure.
- As a maintainer, I want these proofs declared, isolated and failing with the broken property named, and the existing real-terminal scenarios kept truthful under the unconfigured-engine rule, so that a regression cannot slip back in.

## Acceptance Criteria

- **AC-1**: [0] Running the new configuration scenario alone on a real terminal against a fresh engine with no model key shows the unconfigured state together with the minimal information to set and the actions to use.
- **AC-2**: [1] In that session the help action lists the actions the session offers with what each does, and one of the listed actions is exercised successfully.
- **AC-3**: [2] In that session only the settings, help and session-ending actions work, and free text receives a clear explanation that it was not sent to the model.
- **AC-4**: [3] After that explanation the client has not crashed and a following action in the same session still works.
- **AC-5**: [4] Typing a model key in the client's settings draws no character of the value on the terminal, and after the value is accepted the client reports the engine as configured.
- **AC-6**: [5] After the key is set, an ordinary message reaches the model and the model's answer is drawn on the terminal.
- **AC-7**: [6] Inspecting every terminal screen drawn, every answer, the stored conversation transcript and the input history of that run finds no occurrence of the secret value.
- **AC-8**: [7] After the change the engine reports the new effective value and where it comes from, the client holds no stored copy of the value of its own, and the client configures the engine only through the engine's own settings behaviour.
- **AC-9**: [8] When a setting's effective value comes from outside the client — the engine's own runtime environment — rather than from the value stored through the client, the client shows that outside source, distinguishable from the stored source shown before.
- **AC-10**: [9] Once that outside value is no longer in force, the setting's effective value and its shown source are the value stored through the client, or the setting's default when no value is stored.
- **AC-11**: [10] After resetting, from the client, a stored setting with no outside value in force, the effective value and the shown source are the setting's default again.
- **AC-12**: [11] After the reset the engine's own configuration state no longer carries the previously stored value.
- **AC-13**: [12] Configuring a model key together with a model service address that really answers the engine's model request and refuses the presented credential, or answers that no model is served there, and sending a message draws on the terminal a clear explanation that the key and address pair does not work and that one of the two is specified incorrectly, not a generic model failure.
- **AC-14**: [13] The same run shows that the configured address really received the engine's model request and really answered it with that refusal, so the explanation follows a real failing model call.
- **AC-15**: [14] After the explanation the client has not crashed and a following action in the same session still works.
- **AC-16**: [15] Each new scenario run on its own gives the same result as when the declared set runs in another order, and each starts from a state carrying nothing from an earlier scenario.
- **AC-17**: [16] When either new scenario's behaviour is broken, the check fails and names the broken property instead of passing, skipping or recording a substitute path.
- **AC-18**: [17] Both scenarios drive the installed client on a real terminal against a real engine; the external model service's answer is the only thing supplied from outside the product, and no substitute screen, recorded transcript or simulated input is used as evidence.
- **AC-19**: [18] The existing declared real-terminal scenarios named in this task's declared end-to-end scope still pass with their other checks intact, none removed or weakened.
- **AC-20**: [19] Review of the project's end-to-end documentation confirms that both new scenarios are described, what each proves and how they are selected.

## Work Packages

### 1. Unconfigured engine shown on a real terminal
- [0] A named real-terminal scenario in the engine's declared real-terminal verification drives the real installed client on a real terminal against a fresh engine holding no model key, beginning from fully reset state of its own.
- [1] The scenario proves that the client shows the unconfigured state clearly: that the engine is not configured, the minimal information the owner must set, and which client actions to use.
- [2] The scenario proves that on an unconfigured engine only the client's settings action, its help action and its session-ending action work; the help action lists the actions the session offers with what each does, and one of the listed actions is exercised successfully in the same session.
- [3] The scenario proves that free text typed on an unconfigured engine receives a clear explanation that it was not sent to the model, that the client does not crash, and that the session stays usable afterwards because a following action or message in the same session still works.
- [0] Running the new configuration scenario alone on a real terminal against a fresh engine with no model key shows the unconfigured state together with the minimal information to set and the actions to use.
- [1] In that session the help action lists the actions the session offers with what each does, and one of the listed actions is exercised successfully.
- [2] In that session only the settings, help and session-ending actions work, and free text receives a clear explanation that it was not sent to the model.
- [3] After that explanation the client has not crashed and a following action in the same session still works.

### 2. Model key entered without echo and the secret kept inside the engine
- [4] The scenario proves that setting the model key through the client's settings asks for the value without echo — no character of the typed value is drawn on the terminal — and that after a valid key is accepted the client reports the engine as configured.
- [5] The scenario proves that once the engine is configured, an ordinary free-text message reaches the model and the model's answer is drawn on the terminal.
- [6] The scenario proves that the secret value appears on no terminal screen drawn during the scenario, in no answer, in no stored conversation transcript and in no input history.
- [7] The scenario proves that the change is a real change of the engine's own configuration state — the engine reports the new effective value and where it comes from — while the client keeps no stored copy of the value of its own and configures the engine only through the engine's own settings behaviour.
- [4] Typing a model key in the client's settings draws no character of the value on the terminal, and after the value is accepted the client reports the engine as configured.
- [5] After the key is set, an ordinary message reaches the model and the model's answer is drawn on the terminal.
- [6] Inspecting every terminal screen drawn, every answer, the stored conversation transcript and the input history of that run finds no occurrence of the secret value.
- [7] After the change the engine reports the new effective value and where it comes from, the client holds no stored copy of the value of its own, and the client configures the engine only through the engine's own settings behaviour.

### 3. Source visibility, a value supplied from outside the client, and reset to default
- [8] The scenario proves that when a setting's effective value comes from outside the client — the engine's own runtime environment — rather than from the value stored through the client, the client shows that outside source of the effective value, distinguishable from a source that is a stored value.
- [9] The scenario proves the precedence on that setting in both directions: while the outside value is in force the effective value and its shown source are the outside value, and once it is no longer in force the effective value and its shown source are the value stored through the client, or the setting's default when no value is stored.
- [10] The scenario proves that resetting a stored setting from the client returns that setting's effective value and its shown source to the setting's default, on a setting that has no value in force from outside the client at the time of the reset.
- [11] The scenario proves that the reset changes the engine's own configuration state — the previously stored value no longer applies — and not only what the client displays.
- [8] When a setting's effective value comes from outside the client — the engine's own runtime environment — rather than from the value stored through the client, the client shows that outside source, distinguishable from the stored source shown before.
- [9] Once that outside value is no longer in force, the setting's effective value and its shown source are the value stored through the client, or the setting's default when no value is stored.
- [10] After resetting, from the client, a stored setting with no outside value in force, the effective value and the shown source are the setting's default again.
- [11] After the reset the engine's own configuration state no longer carries the previously stored value.

### 4. Broken key and model service address explained from a real failing call
- [12] A second named real-terminal scenario configures, from the client, a model key together with a model service address that cannot work, then triggers an ordinary model request, and proves the owner sees a clear explanation that the key and address pair does not work and that one of the two is specified incorrectly, instead of a generic model failure.
- [13] The scenario obtains the non-working pair from a case the engine classifies as a broken pair: the configured address really answers the engine's model request and refuses the presented credential, or really answers that no model is served at that address; an address that refuses the connection is not used, because the engine reports that case as a generic model failure.
- [14] The scenario proves that the explanation follows a real failing model call made by the engine with the configured pair: the recorded evidence shows the engine's request really reached the configured address and was really answered with that refusal, and behaviour that produces the explanation without a real failing call does not satisfy it.
- [15] The scenario proves that after the explanation the client does not crash and the session remains usable, because a following action in the same session still works.
- [12] Configuring a model key together with a model service address that really answers the engine's model request and refuses the presented credential, or answers that no model is served there, and sending a message draws on the terminal a clear explanation that the key and address pair does not work and that one of the two is specified incorrectly, not a generic model failure.
- [13] The same run shows that the configured address really received the engine's model request and really answered it with that refusal, so the explanation follows a real failing model call.
- [14] After the explanation the client has not crashed and a following action in the same session still works.

### 5. Deterministic isolated proof and existing sessions kept truthful
- [16] Each new scenario is a named member of the declared end-to-end set, can be run on its own, and gives the same outcome alone or in any order with the other scenarios: it starts from fully reset state of its own and leaves none of its state to the next one.
- [17] Each new scenario has a deterministic outcome that can be verified reliably, and on regression the check fails naming the broken property; a skipped, substituted or substitute-input path is never reported as a pass.
- [18] Both scenarios exercise the real user experience: the installed client on a real terminal against a real engine through the product's own interface, with no substitute screen, recorded transcript or simulated input standing in for it. The only thing supplied from outside the product is the external model service's own answer, which the engine receives by really requesting it; the engine's own model request path and its diagnosis of a broken pair run unchanged.
- [19] The existing declared real-terminal scenarios that drive a session against an engine holding no model key are brought into line with the unconfigured-engine behaviour so that each still proves what it proved before — its session runs against an engine that counts as configured where the scenario's subject is not the unconfigured state — and none of their other checks is removed or weakened; the ones this task touches individually are named in its declared end-to-end scope.
- [15] Each new scenario run on its own gives the same result as when the declared set runs in another order, and each starts from a state carrying nothing from an earlier scenario.
- [16] When either new scenario's behaviour is broken, the check fails and names the broken property instead of passing, skipping or recording a substitute path.
- [17] Both scenarios drive the installed client on a real terminal against a real engine; the external model service's answer is the only thing supplied from outside the product, and no substitute screen, recorded transcript or simulated input is used as evidence.
- [18] The existing declared real-terminal scenarios named in this task's declared end-to-end scope still pass with their other checks intact, none removed or weakened.

### 6. Describing the new proof in the end-to-end documentation
- [20] The project's end-to-end documentation describes the two new scenarios, what each proves and how they are selected; its correctness is established by reading the text.
- [19] Review of the project's end-to-end documentation confirms that both new scenarios are described, what each proves and how they are selected.

## End-to-end Scope

—

## Scope Boundaries

- Two new named real-terminal scenarios in the engine's declared real-terminal verification: the configuration lifecycle and the broken key-and-address explanation.
- Declaring both scenarios as individually selectable members of the declared end-to-end set, so a run can exercise only them.
- Full state reset and order independence for both scenarios.
- Failing the check with the name of the broken property on regression.
- Bringing the existing declared real-terminal scenarios that drive a session against an engine holding no model key into line with the unconfigured-engine behaviour, so each still proves what it proved before.
- Describing the two new scenarios in the project's end-to-end documentation, judged by review only.
- Implementing or changing the engine's settings catalog, its settings behaviour, its secret storage, its unconfigured-engine behaviour or its diagnosis of a broken key and address pair — those are delivered by the other tasks of this release.
- Implementing or changing the client's settings panel, its settings text subcommands, its settings action or its help action.
- Redesigning, weakening or deleting any existing declared scenario or unit check.
- Fixing occasional false masking of ordinary words in the client's display redaction.
- A full documentation rewrite; only the end-to-end documentation is brought into line with the new scenarios.
- Any automated check that reads a documentation file.

## Risks

- The scenarios drive behaviour delivered by other tasks of this release — the engine's ownership of configuration, its secret storage, its unconfigured-engine behaviour and its diagnosis of a broken key-and-address pair, plus the client's settings surface and help action; if any of them is incomplete the new scenarios stay failing and hold the release.
- The unconfigured state can be contaminated by shared preparation of the run's engine state; without its own fresh state the scenario's outcome would depend on the order of the set.
- The failing pair must fail the same way on every run without network access: the locally reachable address standing in for the model service must always answer the engine's request the same way, and never refuse the connection, because a refused connection yields the generic model failure this proof must rule out.
- Bringing the existing keyless real-terminal scenarios into line touches their shared preparation and the sessions that prepare an engine state of their own; a careless alignment could silently weaken what those scenarios prove.
- Secret-leak assertions can give false confidence or false alarms depending on how distinctive the secret is and how much terminal state is captured.
- Adding two more scenarios lengthens the declared real-terminal run; an expensive reset would make the run exceed its stated duration budget.
- The client's action names and on-screen wording are owned by the client; wording changes there will break scenario expectations unless the checks are expressed on behaviour rather than exact prose.

## Open Questions

- None.

## Assumptions

- The two new scenarios are named members of the existing declared real-terminal set, one for the configuration lifecycle and one for the broken key-and-address explanation.
- The configuration lifecycle runs as one continuous interactive session: unconfigured state, help, the explanation for free text, setting the model key without echo, the configured transition, a message reaching the model, the secret appearing nowhere, the visible outside value as the source, the stored value visible again once the outside value is gone, and the reset to default.
- The proof of an outside value and the proof of a reset are carried on distinct settings (or the outside value is released before the reset), because precedence keeps a value supplied from outside the client in force over a stored one: while it is in force neither the value nor the source can be the default.
- A fresh engine holding no model key means an engine state carrying no model key and no stored secret, as a newcomer's installation has; the scenario prepares that state itself instead of inheriting prepared engine state, so its outcome does not depend on order.
- The model answer for the step where a message reaches the model is served through the same outside-supplied model access the existing real-terminal scenarios already use; the model service is external to the product, so this is not a substitute user-interface path.
- The failing pair comes from a locally reachable address that stands in for the genuinely external model service and really answers the engine's request: it refuses the presented credential or answers that no model is served there, deterministically on every run and without network access; the engine's own model request path and its diagnosis run unchanged, and an address that refuses the connection is never used.
- The declared real-terminal run's shared engine state today carries no model key, because the model answers of that run are supplied from outside the product; this task gives the sessions whose subject is not the unconfigured state an engine that counts as configured, and brings into line individually the existing scenarios that prepare an engine state of their own — those named in this task's declared end-to-end scope.
- Resetting a setting means removing its stored value so that the default, or a value supplied from outside the client, applies again.
- Failing with the name of the broken property follows the reporting convention already used by the declared real-terminal set.
- Documentation changes are limited to describing the new scenarios in the project's end-to-end documentation and are judged by reading them.

## Related Documents

- docs/program/decisions.md
- docs/program/state.md
- tests/e2e/README.md
- environment.yaml

## Revision History

- 1.0.0 — initial specification: two declared real-terminal scenarios (configuration lifecycle and broken key-and-address explanation), isolation, determinism, failure naming and documentation.
- 1.1.0 — grouped requirements and acceptance into titled work packages of at most four acceptance criteria, and restated them as observable product behaviour without implementation detail.
- 1.2.0 — reworded the duration-budget risk so no runtime operation wording remains in the specification.
- 1.3.0 — fixed three contradictions: the failing pair now comes from an address that really answers the engine's request and refuses the credential (or serves no model), never an address that refuses the connection, with the permitted stand-in for the external model service stated consistently in requirements, constraints and dependencies; the outside-value and reset proofs no longer contradict precedence (the stored value shows again once the outside value is gone, and reset-to-default is asserted on a setting with no outside value in force); and the existing declared real-terminal scenarios whose sessions run against an engine holding no model key are brought into line and named in the declared end-to-end scope.
- 1.4.0 — grouped every requirement and acceptance criterion into six cohesive work packages of at most four acceptance criteria each with integer indices, and removed every implementation, interface, protocol and environment wording from requirements, acceptance, constraints, goals, user stories, risks, open questions and assumptions.
- 1.5.0 — gave every work package an explicit title.


## Summary

Addressed the remaining failure of the declared `configuration_lifecycle` real-terminal scenario: the "engine reported as configured" check no longer scans every line of the terminal screen, where earlier free-text explanations and refused-command answers still naming the unconfigured engine defeated it. The scenario now reads the configuration state from the client's own unconfigured state notice block (the block stating the engine is not configured, naming the missing data and listing the available commands) through a new `Steps._state_notice` reader; the opening check uses the same reader. The client ends the unconfigured state in the same session without a restart and draws no unconfigured notice after the key is accepted, as observed on the real stack, so no client change was required. Added unit checks that the opening notice is read from the notice block, that earlier explanations/refusals are not mistaken for it, and that a notice kept after the key is accepted is still detected. Verified the scenario passes on the real stack with the installed client and real engine (`SCENARIO run_client_terminal_e2e.py::configuration_lifecycle ... passed in 73.373s`) and that the unit checks pass.

## Files Changed

This task's own work only; work another task recorded is not part of it.

- `environment.yaml`
- `tests/e2e/README.md`
- `tests/e2e/run_client_terminal_e2e.py`
- `tests/test_client_terminal_configuration.py`

## Commands

- `["ls", "docs/program"]` → exit 0
- `["ls", "docs/program/specs"]` → exit 0
- `["ls", "docs/program/tasks"]` → exit 0
- `["python3", "-c", "import os,shutil; print('Xvfb', shutil.which('Xvfb')); print('xterm', shutil.which('xterm')); print('code env', os.environ.get('FORGEL_REPO_CODE')); print('sdk env', os.environ.get('FORGEL_REPO_SDK')); print('exists', os.path.isdir(os.path.join(os.getcwd(),'..','code')))"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_client_terminal_gate"]` → exit 0
- `["ls", "../code"]` → exit 0
- `["ls", "../sdk"]` → exit 0
- `["python3", "-m", "forgel.test_wrapper", "--adapter", "forgel-e2e", "--", "env", "FORGEL_E2E_SCENARIOS=startup_identity", "PYTHONPATH=src", "python3", "tests/e2e/run_client_terminal_e2e.py"]` → exit 0
- `["python3", "-m", "forgel.test_wrapper", "--adapter", "forgel-e2e", "--", "env", "FORGEL_E2E_SCENARIOS=free_text", "PYTHONPATH=src", "python3", "tests/e2e/run_client_terminal_e2e.py"]` → exit 1
- `["python3", "-m", "py_compile", "tests/e2e/run_client_terminal_e2e.py"]` → exit 2
- `["python3", "-m", "unittest", "tests.test_client_terminal_gate", "tests.test_client_terminal_remote"]` → exit 0
- `["python3", "-m", "forgel.test_wrapper", "--adapter", "forgel-e2e", "--", "env", "FORGEL_E2E_SCENARIOS=configuration_lifecycle", "PYTHONPATH=src", "python3", "tests/e2e/run_client_terminal_e2e.py"]` → exit 1
- `["python3", "-m", "forgel.test_wrapper", "--adapter", "forgel-e2e", "--", "env", "FORGEL_E2E_SCENARIOS=configuration_lifecycle", "PYTHONPATH=src", "python3", "tests/e2e/run_client_terminal_e2e.py"]` → exit 1
- `["python3", "-m", "forgel.test_wrapper", "--adapter", "forgel-e2e", "--", "env", "FORGEL_E2E_SCENARIOS=configuration_lifecycle", "PYTHONPATH=src", "python3", "tests/e2e/run_client_terminal_e2e.py"]` → exit 1
- `["python3", "-m", "forgel.test_wrapper", "--adapter", "forgel-e2e", "--", "env", "FORGEL_E2E_SCENARIOS=configuration_lifecycle", "PYTHONPATH=src", "python3", "tests/e2e/run_client_terminal_e2e.py"]` → exit 1
- `["python3", "-c", "import os,sys; sys.path.insert(0,'src'); from forgel import settings; os.environ['FORGEL_MODEL_RETRIES']='3'; print(settings.entry('models.retries', home='/tmp/none', environ=None))"]` → exit 0
- `["python3", "-m", "forgel.test_wrapper", "--adapter", "forgel-e2e", "--", "env", "FORGEL_E2E_SCENARIOS=configuration_lifecycle", "PYTHONPATH=src", "python3", "tests/e2e/run_client_terminal_e2e.py"]` → exit 0
- `["python3", "-m", "forgel.test_wrapper", "--adapter", "forgel-e2e", "--", "env", "FORGEL_E2E_SCENARIOS=broken_key_endpoint", "PYTHONPATH=src", "python3", "tests/e2e/run_client_terminal_e2e.py"]` → exit 1
- `["python3", "-m", "forgel.test_wrapper", "--adapter", "forgel-e2e", "--", "env", "FORGEL_E2E_SCENARIOS=broken_key_endpoint", "PYTHONPATH=src", "python3", "tests/e2e/run_client_terminal_e2e.py"]` → exit 1
- `["python3", "-m", "forgel.test_wrapper", "--adapter", "forgel-e2e", "--", "env", "FORGEL_E2E_SCENARIOS=broken_key_endpoint", "PYTHONPATH=src", "python3", "tests/e2e/run_client_terminal_e2e.py"]` → exit 1
- `["python3", "-m", "forgel.test_wrapper", "--adapter", "forgel-e2e", "--", "env", "FORGEL_E2E_SCENARIOS=broken_key_endpoint", "PYTHONPATH=src", "python3", "tests/e2e/run_client_terminal_e2e.py"]` → exit 1
- `["python3", "-m", "forgel.test_wrapper", "--adapter", "forgel-e2e", "--", "env", "FORGEL_E2E_SCENARIOS=broken_key_endpoint", "PYTHONPATH=src", "python3", "tests/e2e/run_client_terminal_e2e.py"]` → exit 0
- `["python3", "-m", "forgel.test_wrapper", "--adapter", "forgel-e2e", "--", "env", "FORGEL_E2E_SCENARIOS=broken_key_endpoint,configuration_lifecycle,free_text", "PYTHONPATH=src", "python3", "tests/e2e/run_client_terminal_e2e.py"]` → exit 0
- `["python3", "-m", "forgel.test_wrapper", "--adapter", "forgel-e2e", "--", "env", "FORGEL_E2E_SCENARIOS=remote_daemon", "PYTHONPATH=src", "python3", "tests/e2e/run_client_terminal_e2e.py"]` → exit 0
- `["python3", "-m", "forgel.test_wrapper", "--adapter", "forgel-e2e", "--", "env", "FORGEL_E2E_SCENARIOS=pickup_planning", "PYTHONPATH=src", "python3", "tests/e2e/run_client_terminal_e2e.py"]` → exit 0
- `["python3", "-m", "forgel.test_wrapper", "--adapter", "forgel-e2e", "--", "env", "FORGEL_E2E_SCENARIOS=pickup_requirements,pickup_coding,pickup_quality,pickup_review,pickup_audit,pickup_finalization", "PYTHONPATH=src", "python3", "tests/e2e/run_client_terminal_e2e.py"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_client_terminal_configuration", "tests.test_client_terminal_gate", "tests.test_client_terminal_remote"]` → exit 0
- `["python3", "-m", "unittest", "discover", "-s", "tests", "-p", "test_client_terminal*.py"]` → exit 0
- `["python3", "-m", "forgel.test_wrapper", "--adapter", "forgel-e2e", "--", "env", "FORGEL_E2E_SCENARIOS=configuration_lifecycle", "PYTHONPATH=src", "python3", "tests/e2e/run_client_terminal_e2e.py"]` → exit 0
- `["python3", "-m", "forgel.test_wrapper", "--adapter", "forgel-e2e", "--", "env", "FORGEL_E2E_SCENARIOS=configuration_lifecycle", "PYTHONPATH=src", "python3", "tests/e2e/run_client_terminal_e2e.py"]` → exit 0
- `["python3", "-m", "forgel.test_wrapper", "--adapter", "forgel-e2e", "--", "env", "FORGEL_E2E_SCENARIOS=configuration_lifecycle", "PYTHONPATH=src", "python3", "tests/e2e/run_client_terminal_e2e.py"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_client_terminal_configuration", "tests.test_client_terminal_gate", "tests.test_client_terminal_remote"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_client_terminal_configuration", "tests.test_client_terminal_gate", "tests.test_client_terminal_remote"]` → exit 0
- `["ls", "-lt", "tmp"]` → exit 0
- `["python3", "-m", "forgel.test_wrapper", "--adapter", "forgel-e2e", "--", "env", "FORGEL_E2E_DEBUG_SCREEN=1", "FORGEL_E2E_SCENARIOS=configuration_lifecycle", "PYTHONPATH=src", "python3", "tests/e2e/run_client_terminal_e2e.py"]` → exit 1
- `["ls", "-lt", "docs/program/tasks"]` → exit 0
- `["ls", "-lt", "docs/program/specs"]` → exit 0
- `["ls", "-lt", "docs/program"]` → exit 0
- `["ls", "-lt", "docs/program/command-output"]` → exit 0
- `["grep", "-rl", "configuration_lifecycle", "docs/program/command-output"]` → exit 0
- `["grep", "-n", "-A", "4", "configuration lifecycle: after the key is accepted", "docs/program/command-output/20270101T133213-users-okalistratov-local-share-forgel-ve-exit1.txt"]` → exit 0
- `["grep", "-n", "-A", "4", "configuration lifecycle: after the key is accepted", "docs/program/command-output/20270101T140504-users-okalistratov-local-share-forgel-ve-exit1.txt"]` → exit 0
- `["grep", "-c", "the engine is configured", "docs/program/command-output/20270101T133213-users-okalistratov-local-share-forgel-ve-exit1.txt"]` → exit 1
- `["grep", "-n", "the engine is configured", "docs/program/command-output/20270101T133213-users-okalistratov-local-share-forgel-ve-exit1.txt"]` → exit 1
- `["grep", "-o", "[^[]*not configured[^]]*", "docs/program/command-output/20270101T133213-users-okalistratov-local-share-forgel-ve-exit1.txt"]` → exit 1
- `["grep", "-n", "not configured", "docs/program/command-output/20270101T133213-users-okalistratov-local-share-forgel-ve-exit1.txt"]` → exit 1
- `["python3", "-m", "unittest", "tests.test_client_terminal_configuration", "tests.test_client_terminal_gate", "tests.test_client_terminal_remote"]` → exit 0
- `["python3", "-m", "py_compile", "tests/e2e/run_client_terminal_e2e.py"]` → exit 2
- `["python3", "-m", "forgel.test_wrapper", "--adapter", "forgel-e2e", "--", "env", "FORGEL_E2E_SCENARIOS=configuration_lifecycle", "PYTHONPATH=src", "python3", "tests/e2e/run_client_terminal_e2e.py"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_client_terminal_configuration"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_client_terminal_configuration", "tests.test_client_terminal_gate", "tests.test_client_terminal_remote"]` → exit 0

## Final Test Output

```
running tests.test_client_terminal_configuration.ConfigurationCommandOutcomeTest.test_a_success_needs_the_command_result_and_its_outcome
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_configuration.ConfigurationCommandOutcomeTest.test_a_success_needs_the_command_result_and_its_outcome", "type": "test_start"}
passed tests.test_client_terminal_configuration.ConfigurationCommandOutcomeTest.test_a_success_needs_the_command_result_and_its_outcome (0.000s)
running tests.test_client_terminal_configuration.ConfigurationScenarioDeclarationTest.test_both_scenarios_are_declared_in_order
FORGEL_TEST_EVENT {"duration": 0.000305, "status": "passed", "test": "tests.test_client_terminal_configuration.ConfigurationCommandOutcomeTest.test_a_success_needs_the_command_result_and_its_outcome", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_configuration.ConfigurationScenarioDeclarationTest.test_both_scenarios_are_declared_in_order", "type": "test_start"}
passed tests.test_client_terminal_configuration.ConfigurationScenarioDeclarationTest.test_both_scenarios_are_declared_in_order (0.010s)
running tests.test_client_terminal_configuration.ConfigurationScenarioDeclarationTest.test_each_scenario_is_selected_on_its_own_and_in_another_order
FORGEL_TEST_EVENT {"duration": 0.010197, "status": "passed", "test": "tests.test_client_terminal_configuration.ConfigurationScenarioDeclarationTest.test_both_scenarios_are_declared_in_order", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_configuration.ConfigurationScenarioDeclarationTest.test_each_scenario_is_selected_on_its_own_and_in_another_order", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 0.000126, "status": "passed", "test": "tests.test_client_terminal_configuration.ConfigurationScenarioDeclarationTest.test_each_scenario_is_selected_on_its_own_and_in_another_order", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_configuration.ConfigurationScenarioDeclarationTest.test_the_configuration_scenario_manages_its_daemon_lifecycle", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 8.5e-05, "status": "passed", "test": "tests.test_client_terminal_configuration.ConfigurationScenarioDeclarationTest.test_the_configuration_scenario_manages_its_daemon_lifecycle", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_configuration.ConfigurationSurfacesScenarioTest.test_both_surfaces_are_declared_scenarios_of_the_gate", "type": "test_start"}
passed tests.test_client_terminal_configuration.ConfigurationScenarioDeclarationTest.test_each_scenario_is_selected_on_its_own_and_in_another_order (0.000s)
running tests.test_client_terminal_configuration.ConfigurationScenarioDeclarationTest.test_the_configuration_scenario_manages_its_daemon_lifecycle
passed tests.test_client_terminal_configuration.ConfigurationScenarioDeclarationTest.test_the_configuration_scenario_manages_its_daemon_lifecycle (0.000s)
running tests.test_client_terminal_configuration.ConfigurationSurfacesScenarioTest.test_both_surfaces_are_declared_scenarios_of_the_gate
passed tests.test_client_terminal_configuration.ConfigurationSurfacesScenarioTest.test_both_surfaces_are_declared_scenarios_of_the_gate (0.004s)
running tests.test_client_terminal_configuration.ConfigurationSurfacesScenarioTest.test_each_surface_is_selected_by_name_alone_and_in_another_order
passed tests.test_client_terminal_configuration.ConfigurationSurfacesScenarioTest.test_each_surface_is_selected_by_name_alone_and_in_another_order (0.000s)
FORGEL_TEST_EVENT {"duration": 0.003895, "status": "passed", "test": "tests.test_client_terminal_configuration.ConfigurationSurfacesScenarioTest.test_both_surfaces_are_declared_scenarios_of_the_gate", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_configuration.ConfigurationSurfacesScenarioTest.test_each_surface_is_selected_by_name_alone_and_in_another_order", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 0.000241, "status": "passed", "test": "tests.test_client_terminal_configuration.ConfigurationSurfacesScenarioTest.test_each_surface_is_selected_by_name_alone_and_in_another_order", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_configuration.OfferedValueTest.test_the_offered_setting_takes_a_value_that_differs_and_the_engine_accepts", "type": "test_start"}
running tests.test_client_terminal_configuration.OfferedValueTest.test_the_offered_setting_takes_a_value_that_differs_and_the_engine_accepts
passed tests.test_client_terminal_configuration.OfferedValueTest.test_the_offered_setting_takes_a_value_that_differs_and_the_engine_accepts (0.001s)
running tests.test_client_terminal_configuration.PanelReadingTest.test_a_panel_row_is_read_for_its_own_key_only
passed tests.test_client_terminal_configuration.PanelReadingTest.test_a_panel_row_is_read_for_its_own_key_only (0.000s)
running tests.test_client_terminal_configuration.PanelReadingTest.test_a_panel_row_reads_its_key_its_value_and_its_source
passed tests.test_client_terminal_configuration.PanelReadingTest.test_a_panel_row_reads_its_key_its_value_and_its_source (0.000s)
running tests.test_client_terminal_configuration.PanelReadingTest.test_the_answer_rows_are_read_below_the_list
passed tests.test_client_terminal_configuration.PanelReadingTest.test_the_answer_rows_are_read_below_the_list (0.000s)
running tests.test_client_terminal_configuration.PanelReadingTest.test_the_group_is_the_heading_the_engine_groups_by
passed tests.test_client_terminal_configuration.PanelReadingTest.test_the_group_is_the_heading_the_engine_groups_by (0.000s)
running tests.test_client_terminal_configuration.PanelReadingTest.test_the_panel_is_open_at_its_first_setting_under_its_first_group
passed tests.test_client_terminal_configuration.PanelReadingTest.test_the_panel_is_open_at_its_first_setting_under_its_first_group (0.000s)
running tests.test_client_terminal_configuration.PresentedValueTest.test_a_value_the_engine_does_not_report_is_refused
FORGEL_TEST_EVENT {"duration": 0.001368, "status": "passed", "test": "tests.test_client_terminal_configuration.OfferedValueTest.test_the_offered_setting_takes_a_value_that_differs_and_the_engine_accepts", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_configuration.PanelReadingTest.test_a_panel_row_is_read_for_its_own_key_only", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 0.00016, "status": "passed", "test": "tests.test_client_terminal_configuration.PanelReadingTest.test_a_panel_row_is_read_for_its_own_key_only", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_configuration.PanelReadingTest.test_a_panel_row_reads_its_key_its_value_and_its_source", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 0.000119, "status": "passed", "test": "tests.test_client_terminal_configuration.PanelReadingTest.test_a_panel_row_reads_its_key_its_value_and_its_source", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_configuration.PanelReadingTest.test_the_answer_rows_are_read_below_the_list", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 0.000113, "status": "passed", "test": "tests.test_client_terminal_configuration.PanelReadingTest.test_the_answer_rows_are_read_below_the_list", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_configuration.PanelReadingTest.test_the_group_is_the_heading_the_engine_groups_by", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 0.000154, "status": "passed", "test": "tests.test_client_terminal_configuration.PanelReadingTest.test_the_group_is_the_heading_the_engine_groups_by", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_configuration.PanelReadingTest.test_the_panel_is_open_at_its_first_setting_under_its_first_group", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 0.000143, "status": "passed", "test": "tests.test_client_terminal_configuration.PanelReadingTest.test_the_panel_is_open_at_its_first_setting_under_its_first_group", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_configuration.PresentedValueTest.test_a_value_the_engine_does_not_report_is_refused", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 0.000312, "status": "passed", "test": "tests.test_client_terminal_configuration.PresentedValueTest.test_a_value_the_engine_does_not_report_is_refused", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_configuration.PresentedValueTest.test_the_engine_value_is_recognised_in_the_form_the_panel_draws", "type": "test_start"}
passed tests.test_client_terminal_configuration.PresentedValueTest.test_a_value_the_engine_does_not_report_is_refused (0.000s)
running tests.test_client_terminal_configuration.PresentedValueTest.test_the_engine_value_is_recognised_in_the_form_the_panel_draws
passed tests.test_client_terminal_configuration.PresentedValueTest.test_the_engine_value_is_recognised_in_the_form_the_panel_draws (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000488, "status": "passed", "test": "tests.test_client_terminal_configuration.PresentedValueTest.test_the_engine_value_is_recognised_in_the_form_the_panel_draws", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_configuration.RefusingEndpointTest.test_it_refuses_a_model_request_with_unauthorized", "type": "test_start"}
running tests.test_client_terminal_configuration.RefusingEndpointTest.test_it_refuses_a_model_request_with_unauthorized
passed tests.test_client_terminal_configuration.RefusingEndpointTest.test_it_refuses_a_model_request_with_unauthorized (1.053s)
running tests.test_client_terminal_configuration.SettingWindowTest.test_the_value_row_is_kept_when_a_closing_notice_names_the_setting
passed tests.test_client_terminal_configuration.SettingWindowTest.test_the_value_row_is_kept_when_a_closing_notice_names_the_setting (0.000s)
running tests.test_client_terminal_configuration.StateNoticeTest.test_a_state_notice_kept_after_the_key_is_accepted_is_found
passed tests.test_client_terminal_configuration.StateNoticeTest.test_a_state_notice_kept_after_the_key_is_accepted_is_found (0.000s)
running tests.test_client_terminal_configuration.StateNoticeTest.test_earlier_explanations_are_not_read_as_the_state_notice
passed tests.test_client_terminal_configuration.StateNoticeTest.test_earlier_explanations_are_not_read_as_the_state_notice (0.000s)
running tests.test_client_terminal_configuration.StateNoticeTest.test_the_opening_state_notice_names_the_key_and_the_actions
passed tests.test_client_terminal_configuration.StateNoticeTest.test_the_opening_state_notice_names_the_key_and_the_actions (0.000s)
running tests.test_client_terminal_gate.BridgeStateTest.test_reset_clears_progressive_holds_and_reply_times
FORGEL_TEST_EVENT {"duration": 1.052799, "status": "passed", "test": "tests.test_client_terminal_configuration.RefusingEndpointTest.test_it_refuses_a_model_request_with_unauthorized", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_configuration.SettingWindowTest.test_the_value_row_is_kept_when_a_closing_notice_names_the_setting", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 0.000128, "status": "passed", "test": "tests.test_client_terminal_configuration.SettingWindowTest.test_the_value_row_is_kept_when_a_closing_notice_names_the_setting", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_configuration.StateNoticeTest.test_a_state_notice_kept_after_the_key_is_accepted_is_found", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 0.000144, "status": "passed", "test": "tests.test_client_terminal_configuration.StateNoticeTest.test_a_state_notice_kept_after_the_key_is_accepted_is_found", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_configuration.StateNoticeTest.test_earlier_explanations_are_not_read_as_the_state_notice", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 9.6e-05, "status": "passed", "test": "tests.test_client_terminal_configuration.StateNoticeTest.test_earlier_explanations_are_not_read_as_the_state_notice", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_configuration.StateNoticeTest.test_the_opening_state_notice_names_the_key_and_the_actions", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 0.000165, "status": "passed", "test": "tests.test_client_terminal_configuration.StateNoticeTest.test_the_opening_state_notice_names_the_key_and_the_actions", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_gate.BridgeStateTest.test_reset_clears_progressive_holds_and_reply_times", "type": "test_start"}
passed tests.test_client_terminal_gate.BridgeStateTest.test_reset_clears_progressive_holds_and_reply_times (0.002s)
running tests.test_client_terminal_gate.BridgeStateTest.test_reset_forgets_requests_and_restores_the_answers
passed tests.test_client_terminal_gate.BridgeStateTest.test_reset_forgets_requests_and_restores_the_answers (0.001s)
running tests.test_client_terminal_gate.BridgeStateTest.test_the_new_messages_are_answered_deterministically
passed tests.test_client_terminal_gate.BridgeStateTest.test_the_new_messages_are_answered_deterministically (0.000s)
running tests.test_client_terminal_gate.DeadDisplayTest.test_a_dead_display_names_the_failure_and_what_it_observed
passed tests.test_client_terminal_gate.DeadDisplayTest.test_a_dead_display_names_the_failure_and_what_it_observed (0.000s)
running tests.test_client_terminal_gate.DisplayReadinessTest.test_a_display_answering_the_handshake_is_ready
FORGEL_TEST_EVENT {"duration": 0.002136, "status": "passed", "test": "tests.test_client_terminal_gate.BridgeStateTest.test_reset_clears_progressive_holds_and_reply_times", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_gate.BridgeStateTest.test_reset_forgets_requests_and_restores_the_answers", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 0.000813, "status": "passed", "test": "tests.test_client_terminal_gate.BridgeStateTest.test_reset_forgets_requests_and_restores_the_answers", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_gate.BridgeStateTest.test_the_new_messages_are_answered_deterministically", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 0.000182, "status": "passed", "test": "tests.test_client_terminal_gate.BridgeStateTest.test_the_new_messages_are_answered_deterministically", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_gate.DeadDisplayTest.test_a_dead_display_names_the_failure_and_what_it_observed", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 0.000187, "status": "passed", "test": "tests.test_client_terminal_gate.DeadDisplayTest.test_a_dead_display_names_the_failure_and_what_it_observed", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_gate.DisplayReadinessTest.test_a_display_answering_the_handshake_is_ready", "type": "test_start"}
passed tests.test_client_terminal_gate.DisplayReadinessTest.test_a_display_answering_the_handshake_is_ready (0.138s)
FORGEL_TEST_EVENT {"duration": 0.137811, "status": "passed", "test": "tests.test_client_terminal_gate.DisplayReadinessTest.test_a_display_answering_the_handshake_is_ready", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_gate.DisplayReadinessTest.test_a_display_that_does_not_start_names_it_and_what_xvfb_said", "type": "test_start"}
running tests.test_client_terminal_gate.DisplayReadinessTest.test_a_display_that_does_not_start_names_it_and_what_xvfb_said
passed tests.test_client_terminal_gate.DisplayReadinessTest.test_a_display_that_does_not_start_names_it_and_what_xvfb_said (0.004s)
FORGEL_TEST_EVENT {"duration": 0.003591, "status": "passed", "test": "tests.test_client_terminal_gate.DisplayReadinessTest.test_a_display_that_does_not_start_names_it_and_what_xvfb_said", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_gate.DisplayReadinessTest.test_a_display_that_never_answers_ends_the_probe_within_budget", "type": "test_start"}
running tests.test_client_terminal_gate.DisplayReadinessTest.test_a_display_that_never_answers_ends_the_probe_within_budget
passed tests.test_client_terminal_gate.DisplayReadinessTest.test_a_display_that_never_answers_ends_the_probe_within_budget (0.402s)
FORGEL_TEST_EVENT {"duration": 0.402393, "status": "passed", "test": "tests.test_client_terminal_gate.DisplayReadinessTest.test_a_display_that_never_answers_ends_the_probe_within_budget", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_gate.DisplayReadinessTest.test_a_display_that_never_answers_is_stopped_and_cleaned", "type": "test_start"}
running tests.test_client_terminal_gate.DisplayReadinessTest.test_a_display_that_never_answers_is_stopped_and_cleaned
passed tests.test_client_terminal_gate.DisplayReadinessTest.test_a_display_that_never_answers_is_stopped_and_cleaned (0.477s)
FORGEL_TEST_EVENT {"duration": 0.476626, "status": "passed", "test": "tests.test_client_terminal_gate.DisplayReadinessTest.test_a_display_that_never_answers_is_stopped_and_cleaned", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_gate.DisplayReadinessTest.test_a_display_wait_returns_within_its_limit", "type": "test_start"}
running tests.test_client_terminal_gate.DisplayReadinessTest.test_a_display_wait_returns_within_its_limit
passed tests.test_client_terminal_gate.DisplayReadinessTest.test_a_display_wait_returns_within_its_limit (0.317s)
FORGEL_TEST_EVENT {"duration": 0.316977, "status": "passed", "test": "tests.test_client_terminal_gate.DisplayReadinessTest.test_a_display_wait_returns_within_its_limit", "type": "test_finish"}
running tests.test_client_terminal_gate.DisplayReadinessTest.test_a_local_display_names_its_unix_socket
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_gate.DisplayReadinessTest.test_a_local_display_names_its_unix_socket", "type": "test_start"}
passed tests.test_client_terminal_gate.DisplayReadinessTest.test_a_local_display_names_its_unix_socket (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000193, "status": "passed", "test": "tests.test_client_terminal_gate.DisplayReadinessTest.test_a_local_display_names_its_unix_socket", "type": "test_finish"}
running tests.test_client_terminal_gate.DisplayReadinessTest.test_a_run_display_stays_out_of_the_ephemeral_port_range
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_gate.DisplayReadinessTest.test_a_run_display_stays_out_of_the_ephemeral_port_range", "type": "test_start"}
passed tests.test_client_terminal_gate.DisplayReadinessTest.test_a_run_display_stays_out_of_the_ephemeral_port_range (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000214, "status": "passed", "test": "tests.test_client_terminal_gate.DisplayReadinessTest.test_a_run_display_stays_out_of_the_ephemeral_port_range", "type": "test_finish"}
running tests.test_client_terminal_gate.DisplayReadinessTest.test_a_started_process_output_never_fills_a_pipe
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_gate.DisplayReadinessTest.test_a_started_process_output_never_fills_a_pipe", "type": "test_start"}
passed tests.test_client_terminal_gate.DisplayReadinessTest.test_a_started_process_output_never_fills_a_pipe (0.187s)
FORGEL_TEST_EVENT {"duration": 0.186924, "status": "passed", "test": "tests.test_client_terminal_gate.DisplayReadinessTest.test_a_started_process_output_never_fills_a_pipe", "type": "test_finish"}
running tests.test_client_terminal_gate.EmptyTaskListReadingTest.test_a_screen_with_tasks_is_not_read_as_empty
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_gate.EmptyTaskListReadingTest.test_a_screen_with_tasks_is_not_read_as_empty", "type": "test_start"}
passed tests.test_client_terminal_gate.EmptyTaskListReadingTest.test_a_screen_with_tasks_is_not_read_as_empty (0.001s)
FORGEL_TEST_EVENT {"duration": 0.000554, "status": "passed", "test": "tests.test_client_terminal_gate.EmptyTaskListReadingTest.test_a_screen_with_tasks_is_not_read_as_empty", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_gate.EmptyTaskListReadingTest.test_the_client_s_empty_task_list_panel_is_read", "type": "test_start"}
running tests.test_client_terminal_gate.EmptyTaskListReadingTest.test_the_client_s_empty_task_list_panel_is_read
passed tests.test_client_terminal_gate.EmptyTaskListReadingTest.test_the_client_s_empty_task_list_panel_is_read (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000423, "status": "passed", "test": "tests.test_client_terminal_gate.EmptyTaskListReadingTest.test_the_client_s_empty_task_list_panel_is_read", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_gate.EmptyTaskListReadingTest.test_the_engine_s_no_tasks_statement_is_read", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 0.000105, "status": "passed", "test": "tests.test_client_terminal_gate.EmptyTaskListReadingTest.test_the_engine_s_no_tasks_statement_is_read", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_gate.FixtureTest.test_the_empty_project_holds_no_task_and_has_a_repository", "type": "test_start"}
running tests.test_client_terminal_gate.EmptyTaskListReadingTest.test_the_engine_s_no_tasks_statement_is_read
passed tests.test_client_terminal_gate.EmptyTaskListReadingTest.test_the_engine_s_no_tasks_statement_is_read (0.000s)
running tests.test_client_terminal_gate.FixtureTest.test_the_empty_project_holds_no_task_and_has_a_repository
passed tests.test_client_terminal_gate.FixtureTest.test_the_empty_project_holds_no_task_and_has_a_repository (0.639s)
FORGEL_TEST_EVENT {"duration": 0.63936, "status": "passed", "test": "tests.test_client_terminal_gate.FixtureTest.test_the_empty_project_holds_no_task_and_has_a_repository", "type": "test_finish"}
running tests.test_client_terminal_gate.FreeTextReadingTest.test_a_task_without_an_action_answer_is_read_as_a_refusal
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_gate.FreeTextReadingTest.test_a_task_without_an_action_answer_is_read_as_a_refusal", "type": "test_start"}
passed tests.test_client_terminal_gate.FreeTextReadingTest.test_a_task_without_an_action_answer_is_read_as_a_refusal (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000204, "status": "passed", "test": "tests.test_client_terminal_gate.FreeTextReadingTest.test_a_task_without_an_action_answer_is_read_as_a_refusal", "type": "test_finish"}
running tests.test_client_terminal_gate.FreeTextReadingTest.test_an_ordinary_answer_is_not_read_as_a_refusal
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_gate.FreeTextReadingTest.test_an_ordinary_answer_is_not_read_as_a_refusal", "type": "test_start"}
passed tests.test_client_terminal_gate.FreeTextReadingTest.test_an_ordinary_answer_is_not_read_as_a_refusal (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000167, "status": "passed", "test": "tests.test_client_terminal_gate.FreeTextReadingTest.test_an_ordinary_answer_is_not_read_as_a_refusal", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_gate.MissingCapabilityTest.test_a_missing_terminal_program_is_named", "type": "test_start"}
running tests.test_client_terminal_gate.MissingCapabilityTest.test_a_missing_terminal_program_is_named
passed tests.test_client_terminal_gate.MissingCapabilityTest.test_a_missing_terminal_program_is_named (0.002s)
FORGEL_TEST_EVENT {"duration": 0.001844, "status": "passed", "test": "tests.test_client_terminal_gate.MissingCapabilityTest.test_a_missing_terminal_program_is_named", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_gate.MissingCapabilityTest.test_a_missing_x11_library_is_named", "type": "test_start"}
running tests.test_client_terminal_gate.MissingCapabilityTest.test_a_missing_x11_library_is_named
passed tests.test_client_terminal_gate.MissingCapabilityTest.test_a_missing_x11_library_is_named (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000486, "status": "passed", "test": "tests.test_client_terminal_gate.MissingCapabilityTest.test_a_missing_x11_library_is_named", "type": "test_finish"}
running tests.test_client_terminal_gate.ProcessCleanupTest.test_a_leftover_process_is_found_and_cleared
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_gate.ProcessCleanupTest.test_a_leftover_process_is_found_and_cleared", "type": "test_start"}
passed tests.test_client_terminal_gate.ProcessCleanupTest.test_a_leftover_process_is_found_and_cleared (1.387s)
FORGEL_TEST_EVENT {"duration": 1.386715, "status": "passed", "test": "tests.test_client_terminal_gate.ProcessCleanupTest.test_a_leftover_process_is_found_and_cleared", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_gate.ProcessCleanupTest.test_a_terminated_session_ends_the_leader_and_its_children", "type": "test_start"}
running tests.test_client_terminal_gate.ProcessCleanupTest.test_a_terminated_session_ends_the_leader_and_its_children
passed tests.test_client_terminal_gate.ProcessCleanupTest.test_a_terminated_session_ends_the_leader_and_its_children (0.485s)
running tests.test_client_terminal_gate.QuestionListProgressTest.test_a_remaining_count_without_the_position_is_not_enough
passed tests.test_client_terminal_gate.QuestionListProgressTest.test_a_remaining_count_without_the_position_is_not_enough (0.001s)
running tests.test_client_terminal_gate.QuestionListProgressTest.test_a_total_alone_is_not_the_position_and_remaining
passed tests.test_client_terminal_gate.QuestionListProgressTest.test_a_total_alone_is_not_the_position_and_remaining (0.000s)
running tests.test_client_terminal_gate.QuestionListProgressTest.test_the_live_list_states_the_position_and_how_many_remain
passed tests.test_client_terminal_gate.QuestionListProgressTest.test_the_live_list_states_the_position_and_how_many_remain (0.000s)
running tests.test_client_terminal_gate.ScenarioDeclarationTest.test_an_unknown_scenario_is_refused
passed tests.test_client_terminal_gate.ScenarioDeclarationTest.test_an_unknown_scenario_is_refused (0.000s)
running tests.test_client_terminal_gate.ScenarioDeclarationTest.test_every_declared_scenario_is_an_executable_step
passed tests.test_client_terminal_gate.ScenarioDeclarationTest.test_every_declared_scenario_is_an_executable_step (0.001s)
FORGEL_TEST_EVENT {"duration": 0.485285, "status": "passed", "test": "tests.test_client_terminal_gate.ProcessCleanupTest.test_a_terminated_session_ends_the_leader_and_its_children", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_gate.QuestionListProgressTest.test_a_remaining_count_without_the_position_is_not_enough", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 0.000778, "status": "passed", "test": "tests.test_client_terminal_gate.QuestionListProgressTest.test_a_remaining_count_without_the_position_is_not_enough", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_gate.QuestionListProgressTest.test_a_total_alone_is_not_the_position_and_remaining", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 9.4e-05, "status": "passed", "test": "tests.test_client_terminal_gate.QuestionListProgressTest.test_a_total_alone_is_not_the_position_and_remaining", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_gate.QuestionListProgressTest.test_the_live_list_states_the_position_and_how_many_remain", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 8.9e-05, "status": "passed", "test": "tests.test_client_terminal_gate.QuestionListProgressTest.test_the_live_list_states_the_position_and_how_many_remain", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_gate.ScenarioDeclarationTest.test_an_unknown_scenario_is_refused", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 0.000175, "status": "passed", "test": "tests.test_client_terminal_gate.ScenarioDeclarationTest.test_an_unknown_scenario_is_refused", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_gate.ScenarioDeclarationTest.test_every_declared_scenario_is_an_executable_step", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 0.001067, "status": "passed", "test": "tests.test_client_terminal_gate.ScenarioDeclarationTest.test_every_declared_scenario_is_an_executable_step", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_gate.ScenarioDeclarationTest.test_the_declaration_matches_the_gate_scenarios_in_order", "type": "test_start"}
running tests.test_client_terminal_gate.ScenarioDeclarationTest.test_the_declaration_matches_the_gate_scenarios_in_order
passed tests.test_client_terminal_gate.ScenarioDeclarationTest.test_the_declaration_matches_the_gate_scenarios_in_order (0.004s)
running tests.test_client_terminal_gate.ScenarioDeclarationTest.test_the_release_scenarios_are_declared_and_no_unstable_one_is
FORGEL_TEST_EVENT {"duration": 0.003742, "status": "passed", "test": "tests.test_client_terminal_gate.ScenarioDeclarationTest.test_the_declaration_matches_the_gate_scenarios_in_order", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_gate.ScenarioDeclarationTest.test_the_release_scenarios_are_declared_and_no_unstable_one_is", "type": "test_start"}
passed tests.test_client_terminal_gate.ScenarioDeclarationTest.test_the_release_scenarios_are_declared_and_no_unstable_one_is (0.008s)
running tests.test_client_terminal_gate.ScenarioSelectionTest.test_a_selection_sets_the_order_it_runs_in
passed tests.test_client_terminal_gate.ScenarioSelectionTest.test_a_selection_sets_the_order_it_runs_in (0.000s)
running tests.test_client_terminal_gate.ScenarioSelectionTest.test_an_empty_selection_is_the_whole_declared_set
passed tests.test_client_terminal_gate.ScenarioSelectionTest.test_an_empty_selection_is_the_whole_declared_set (0.000s)
running tests.test_client_terminal_gate.StateResetTest.test_the_snapshot_restores_changes_additions_and_removals
FORGEL_TEST_EVENT {"duration": 0.008053, "status": "passed", "test": "tests.test_client_terminal_gate.ScenarioDeclarationTest.test_the_release_scenarios_are_declared_and_no_unstable_one_is", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_gate.ScenarioSelectionTest.test_a_selection_sets_the_order_it_runs_in", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 0.000128, "status": "passed", "test": "tests.test_client_terminal_gate.ScenarioSelectionTest.test_a_selection_sets_the_order_it_runs_in", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_gate.ScenarioSelectionTest.test_an_empty_selection_is_the_whole_declared_set", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 8.3e-05, "status": "passed", "test": "tests.test_client_terminal_gate.ScenarioSelectionTest.test_an_empty_selection_is_the_whole_declared_set", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_gate.StateResetTest.test_the_snapshot_restores_changes_additions_and_removals", "type": "test_start"}
passed tests.test_client_terminal_gate.StateResetTest.test_the_snapshot_restores_changes_additions_and_removals (0.023s)
running tests.test_client_terminal_gate.TerminalWaitBoundTest.test_a_wait_returns_as_soon_as_the_screen_appears
passed tests.test_client_terminal_gate.TerminalWaitBoundTest.test_a_wait_returns_as_soon_as_the_screen_appears (0.000s)
running tests.test_client_terminal_gate.TerminalWaitBoundTest.test_a_wait_that_times_out_returns_the_last_screen_promptly
FORGEL_TEST_EVENT {"duration": 0.023397, "status": "passed", "test": "tests.test_client_terminal_gate.StateResetTest.test_the_snapshot_restores_changes_additions_and_removals", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_gate.TerminalWaitBoundTest.test_a_wait_returns_as_soon_as_the_screen_appears", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 0.000148, "status": "passed", "test": "tests.test_client_terminal_gate.TerminalWaitBoundTest.test_a_wait_returns_as_soon_as_the_screen_appears", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_gate.TerminalWaitBoundTest.test_a_wait_that_times_out_returns_the_last_screen_promptly", "type": "test_start"}
passed tests.test_client_terminal_gate.TerminalWaitBoundTest.test_a_wait_that_times_out_returns_the_last_screen_promptly (0.200s)
FORGEL_TEST_EVENT {"duration": 0.200209, "status": "passed", "test": "tests.test_client_terminal_gate.TerminalWaitBoundTest.test_a_wait_that_times_out_returns_the_last_screen_promptly", "type": "test_finish"}
running tests.test_client_terminal_remote.LocalAccessTest.test_a_fresh_home_has_no_local_access_record
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_remote.LocalAccessTest.test_a_fresh_home_has_no_local_access_record", "type": "test_start"}
passed tests.test_client_terminal_remote.LocalAccessTest.test_a_fresh_home_has_no_local_access_record (0.003s)
FORGEL_TEST_EVENT {"duration": 0.002818, "status": "passed", "test": "tests.test_client_terminal_remote.LocalAccessTest.test_a_fresh_home_has_no_local_access_record", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_remote.LocalAccessTest.test_a_local_credential_counts_as_a_record", "type": "test_start"}
running tests.test_client_terminal_remote.LocalAccessTest.test_a_local_credential_counts_as_a_record
passed tests.test_client_terminal_remote.LocalAccessTest.test_a_local_credential_counts_as_a_record (0.002s)
FORGEL_TEST_EVENT {"duration": 0.00171, "status": "passed", "test": "tests.test_client_terminal_remote.LocalAccessTest.test_a_local_credential_counts_as_a_record", "type": "test_finish"}
running tests.test_client_terminal_remote.LoopbackTest.test_loopback_addresses_are_recognised
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_remote.LoopbackTest.test_loopback_addresses_are_recognised", "type": "test_start"}
passed tests.test_client_terminal_remote.LoopbackTest.test_loopback_addresses_are_recognised (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000355, "status": "passed", "test": "tests.test_client_terminal_remote.LoopbackTest.test_loopback_addresses_are_recognised", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_remote.LoopbackTest.test_the_remote_fixture_names_are_distinct", "type": "test_start"}
running tests.test_client_terminal_remote.LoopbackTest.test_the_remote_fixture_names_are_distinct
passed tests.test_client_terminal_remote.LoopbackTest.test_the_remote_fixture_names_are_distinct (0.000s)
FORGEL_TEST_EVENT {"duration": 9.3e-05, "status": "passed", "test": "tests.test_client_terminal_remote.LoopbackTest.test_the_remote_fixture_names_are_distinct", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_remote.MissingRemotePieceTest.test_an_ordinary_session_screen_names_no_missing_piece", "type": "test_start"}
running tests.test_client_terminal_remote.MissingRemotePieceTest.test_an_ordinary_session_screen_names_no_missing_piece
passed tests.test_client_terminal_remote.MissingRemotePieceTest.test_an_ordinary_session_screen_names_no_missing_piece (0.001s)
FORGEL_TEST_EVENT {"duration": 0.001437, "status": "passed", "test": "tests.test_client_terminal_remote.MissingRemotePieceTest.test_an_ordinary_session_screen_names_no_missing_piece", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_remote.MissingRemotePieceTest.test_the_missing_address_is_named", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 0.000139, "status": "passed", "test": "tests.test_client_terminal_remote.MissingRemotePieceTest.test_the_missing_address_is_named", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_remote.MissingRemotePieceTest.test_the_missing_token_is_named", "type": "test_start"}
running tests.test_client_terminal_remote.MissingRemotePieceTest.test_the_missing_address_is_named
passed tests.test_client_terminal_remote.MissingRemotePieceTest.test_the_missing_address_is_named (0.000s)
running tests.test_client_terminal_remote.MissingRemotePieceTest.test_the_missing_token_is_named
passed tests.test_client_terminal_remote.MissingRemotePieceTest.test_the_missing_token_is_named (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000106, "status": "passed", "test": "tests.test_client_terminal_remote.MissingRemotePieceTest.test_the_missing_token_is_named", "type": "test_finish"}
running tests.test_client_terminal_remote.ProtectedChannelTest.test_a_verified_forwarded_connection_holds
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_remote.ProtectedChannelTest.test_a_verified_forwarded_connection_holds", "type": "test_start"}
passed tests.test_client_terminal_remote.ProtectedChannelTest.test_a_verified_forwarded_connection_holds (0.000s)
FORGEL_TEST_EVENT {"duration": 0.0002, "status": "passed", "test": "tests.test_client_terminal_remote.ProtectedChannelTest.test_a_verified_forwarded_connection_holds", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_remote.ProtectedChannelTest.test_an_unverified_or_plain_path_does_not_hold", "type": "test_start"}
running tests.test_client_terminal_remote.ProtectedChannelTest.test_an_unverified_or_plain_path_does_not_hold
passed tests.test_client_terminal_remote.ProtectedChannelTest.test_an_unverified_or_plain_path_does_not_hold (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000146, "status": "passed", "test": "tests.test_client_terminal_remote.ProtectedChannelTest.test_an_unverified_or_plain_path_does_not_hold", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_remote.RefusalTest.test_an_ordinary_answer_is_not_a_refusal", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 0.000104, "status": "passed", "test": "tests.test_client_terminal_remote.RefusalTest.test_an_ordinary_answer_is_not_a_refusal", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_remote.RefusalTest.test_refusal_statements_are_recognised", "type": "test_start"}
running tests.test_client_terminal_remote.RefusalTest.test_an_ordinary_answer_is_not_a_refusal
passed tests.test_client_terminal_remote.RefusalTest.test_an_ordinary_answer_is_not_a_refusal (0.000s)
running tests.test_client_terminal_remote.RefusalTest.test_refusal_statements_are_recognised
passed tests.test_client_terminal_remote.RefusalTest.test_refusal_statements_are_recognised (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000165, "status": "passed", "test": "tests.test_client_terminal_remote.RefusalTest.test_refusal_statements_are_recognised", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_remote.RemoteEngineUseTest.test_a_lifecycle_or_forbidden_invocation_does_not_hold", "type": "test_start"}
running tests.test_client_terminal_remote.RemoteEngineUseTest.test_a_lifecycle_or_forbidden_invocation_does_not_hold
passed tests.test_client_terminal_remote.RemoteEngineUseTest.test_a_lifecycle_or_forbidden_invocation_does_not_hold (0.001s)
FORGEL_TEST_EVENT {"duration": 0.000632, "status": "passed", "test": "tests.test_client_terminal_remote.RemoteEngineUseTest.test_a_lifecycle_or_forbidden_invocation_does_not_hold", "type": "test_finish"}
running tests.test_client_terminal_remote.RemoteEngineUseTest.test_a_version_report_only_holds
passed tests.test_client_terminal_remote.RemoteEngineUseTest.test_a_version_report_only_holds (0.000s)
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_remote.RemoteEngineUseTest.test_a_version_report_only_holds", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 0.00011, "status": "passed", "test": "tests.test_client_terminal_remote.RemoteEngineUseTest.test_a_version_report_only_holds", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_remote.RemoteScenarioDeclarationTest.test_the_remote_scenario_is_declared_and_executable", "type": "test_start"}
running tests.test_client_terminal_remote.RemoteScenarioDeclarationTest.test_the_remote_scenario_is_declared_and_executable
passed tests.test_client_terminal_remote.RemoteScenarioDeclarationTest.test_the_remote_scenario_is_declared_and_executable (0.007s)
FORGEL_TEST_EVENT {"duration": 0.006851, "status": "passed", "test": "tests.test_client_terminal_remote.RemoteScenarioDeclarationTest.test_the_remote_scenario_is_declared_and_executable", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_remote.RemoteScenarioDeclarationTest.test_the_remote_scenario_runs_on_its_own_and_in_order", "type": "test_start"}
running tests.test_client_terminal_remote.RemoteScenarioDeclarationTest.test_the_remote_scenario_runs_on_its_own_and_in_order
passed tests.test_client_terminal_remote.RemoteScenarioDeclarationTest.test_the_remote_scenario_runs_on_its_own_and_in_order (0.000s)
running tests.test_client_terminal_remote.SecretTest.test_a_secret_in_any_observation_is_detected
FORGEL_TEST_EVENT {"duration": 0.000122, "status": "passed", "test": "tests.test_client_terminal_remote.RemoteScenarioDeclarationTest.test_the_remote_scenario_runs_on_its_own_and_in_order", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_remote.SecretTest.test_a_secret_in_any_observation_is_detected", "type": "test_start"}
passed tests.test_client_terminal_remote.SecretTest.test_a_secret_in_any_observation_is_detected (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000104, "status": "passed", "test": "tests.test_client_terminal_remote.SecretTest.test_a_secret_in_any_observation_is_detected", "type": "test_finish"}

----------------------------------------------------------------------
Ran 69 tests in 5.376s

OK
FORGEL_TEST_EVENT {"failed": 0, "passed": 69, "skipped": 0, "status": "passed", "terminated": 0, "type": "summary"}

```

## Actions

- search_files: configured|not_configured|unconfigured @ tests/e2e/run_client_terminal_e2e.py — Locate the configured-state checks in the retry scenario.
- read_file: tests/e2e/run_client_terminal_e2e.py — Read the configuration_lifecycle scenario to find the failing configured-state check.
- read_file: tests/e2e/run_client_terminal_e2e.py — Read the remaining configuration_lifecycle scenario checks including the failing one.
- search_files: def _latest_window|def _enter_secret|def _wait_latest|def _still|def _session|def _submit_typed|CONFIG_MASK|CONFIG_SECRET|CONFIG_FREE_TEXT|CONFIG_OVERLAY_FILE @ tests/e2e/run_client_terminal_e2e.py — Find the helpers used in the configuration scenario so I can see how to read the state notice.
- read_file: tests/test_client_terminal_configuration.py — Read the unit tests added for the new scenarios.
- read_file: tests/e2e/run_client_terminal_e2e.py — Read session helpers to see how the client is launched and how screens are captured.
- read_file: tests/e2e/run_client_terminal_e2e.py — Read configuration scenario helpers including latest window, waiting and secret entry.
- run: ['ls', '-lt', 'tmp'] — Check for recent e2e run logs stored inside the repository.
- search_files: engine: not configured|not configured @ tests/e2e/README.md — Check the e2e documentation for the unconfigured state wording.
- recall: from 135 — Review the most recent edits and run results from the previous session.
- recall: from 140 — See the last scenario run output and current check status.
- search_files: not configured @ tests — Find how the unconfigured notice text appears in existing checks.
- search_files: configuration|state notice @ tests/e2e/README.md — Read the e2e documentation of the configuration scenarios and notice.
- read_file: tests/test_configuration_state.py — Read how the unconfigured state notice text is produced and checked.
- read_file: tests/e2e/README.md — Review the e2e documentation of the two configuration scenarios.
- read_file: tests/e2e/run_client_terminal_e2e.py — Read the rest of configuration_lifecycle to see helpers and checks.
- search_files: ^def (input_window_text|first_frame_drawn|screen_lines|_text|tail|secret_appears)|^STATE|^HEADER|^REGION|── state @ tests/e2e/run_client_terminal_e2e.py — Find screen parsing helpers that identify client regions.
- read_file: tests/e2e/run_client_terminal_e2e.py — Read screen constants and patterns for the client's regions.
- read_file: tests/e2e/run_client_terminal_e2e.py — Read input_window_text helper.
- read_file: tests/e2e/run_client_terminal_e2e.py — Read first_frame_drawn helper to understand screen structure.
- search_files: def describe|class ConfigurationReport|not configured|configured @ src/forgel/settings.py — Read the engine's configured-state report text that the client shows.
- read_file: tests/test_configuration_state.py — Read the rest of the configuration state tests to see the report wording.
- edit_file: tests/e2e/run_client_terminal_e2e.py — Temporarily dump the opening screen to see the client's state notice shape.
- edit_file: tests/e2e/run_client_terminal_e2e.py — Temporarily dump the screen after the key is accepted to locate the state notice.
- run: ['python3', '-m', 'forgel.test_wrapper', '--adapter', 'forgel-e2e', '--', 'env', 'FORGEL_E2E_DEBUG_SCREEN=1', 'FORGEL_E2E_SCENARIOS=configuration_lifecycle', 'PYTHONPATH=src', 'python3', 'tests/e2e/run_client_terminal_e2e.py'] — Run the configuration scenario with debug screen dumps to observe the client's state notice.
- context_page: obs-253 page 2 — Read the configured screen dump and the failing check detail.
- read_file: src/forgel/settings.py — Read the engine's configuration report and state text the client consumes.
- search_files: settings-state|configuration_report|ConfigurationReport|not configured|configured @ src/forgel/daemon_api.py — Find the daemon API settings-state operation and its payload.
- search_files: settings-state|settings_state|describe\(\) @ src/forgel — Find the settings-state operation implementation and payload text.
- read_file: src/forgel/api_settings.py — Read the settings-state operation payload the client receives.
- search_files: settings-state|settings_state|notice|unconfigured|not configured @ tests/test_daemon_api_settings.py — Check expected settings-state payload fields used by the client and tests.
- read_file: docs/program/state.md — Check the current release task statuses to know which client-side pieces are delivered.
- run: ['ls', '-lt', 'docs/program/tasks'] — List release task records and their recent updates.
- run: ['python3', '-c', "import json,pathlib\nfor n in ['20261231181951_report-the-configured-state-and-explain-.json','20261231181951_show-the-unconfigured-engine-state-and-t.json','20270101000844_prove-the-forgel-code-configuration-surf.json','20261231181951_prove-configuration-from-the-client-and-.json']:\n p=pathlib.Path('docs/program/tasks')/n\n d=json.loads(p.read_text())\n print(n, '|', d.get('status'), '|', d.get('title'))\n print('  keys:', sorted(d.keys()))\n"] — Check statuses and structure of related release tasks.
- search_files: "status"|"title"|"stage" @ docs/program/tasks/20261231181951_report-the-configured-state-and-explain-.json — Check whether the configured-state client/engine task passed.
- search_files: "status"|"title"|"stage" @ docs/program/tasks/20261231181951_show-the-unconfigured-engine-state-and-t.json — Check whether the unconfigured-state task passed.
- search_files: "status"|"title"|"stage" @ docs/program/tasks/20270101000844_prove-the-forgel-code-configuration-surf.json — Check status of the configuration surfaces e2e task.
- read_file: docs/program/tasks/20261231181951_report-the-configured-state-and-explain-.json — Inspect the task record structure to find status and review outcome.
- read_file: docs/program/tasks/20261231181951_show-the-unconfigured-engine-state-and-t.json — Read the client-side unconfigured-state task summary and repository.
- read_file: docs/program/tasks/20261231181951_add-the-forgel-code-configuration-comman.json — Read the client configuration command task summary.
- read_file: tests/e2e/run_client_terminal_e2e.py — Read the broken_key_endpoint scenario to see how it sets settings and observes the client.
- search_files: engine is configured|engine is not configured|missing or unusable|Available commands @ tests/e2e/run_client_terminal_e2e.py — See how other scenarios observe the client's unconfigured/configured notices.
- search_files: def settings_panel|def configuration_commands @ tests/e2e/run_client_terminal_e2e.py — Locate the other configuration scenarios for comparison.
- read_file: tests/e2e/run_client_terminal_e2e.py — Read the settings_panel scenario to see how it observes client state and panel headings.
- search_files: configured|notice|state @ docs/program/specs/20261231181951_show-the-unconfigured-engine-state-and-t.md — Read the client specification to see what the configured notice is supposed to be.
- run: ['ls', '-lt', 'docs/program/specs'] — List the specs of the release tasks.
- search_files: configured|notice @ docs/program/specs/20261231181951_show-the-unconfigured-engine-state-and-t.md — Search the client-side unconfigured-state spec for the notice wording and returning-to-normal behaviour.
- read_file: docs/program/specs/20261231181951_show-the-unconfigured-engine-state-and-t.md — Check the spec file content and whether it holds this task's spec only.
- search_files: not configured|configured|notice|settings-state|settings_state @ ../code/forgel_code — Inspect the installed client's rendering of the unconfigured state notice to identify it on the screen.
- search_files: Acceptance Criteria|notice|reports the engine|configured @ docs/program/specs/20261231181951_show-the-unconfigured-engine-state-and-t.md — Read the client task's acceptance to understand how the configured transition is observed.
- search_files: configured @ docs/program/specs/20261231181951_show-the-unconfigured-engine-state-and-t.md — Retry searching the client spec for the configured transition.
- read_file: docs/program/specs/20261231181951_show-the-unconfigured-engine-state-and-t.md — Read the client specification requirements and acceptance criteria.
- run: ['ls', '-lt', 'docs/program'] — Look for recent program artifacts that may hold the e2e output referenced by the review.
- search_files: configuration_lifecycle @ docs/program — Find reports mentioning the failing configuration_lifecycle check.
- run: ['ls', '-lt', 'docs/program/command-output'] — Find the stored e2e command output referenced by the review.
- search_files: configuration_lifecycle @ docs/program/command-output — Find stored e2e output containing the failing configuration_lifecycle check.
- bash: grep -l "configuration_lifecycle" docs/program/command-output/* | tail -5 — Locate the stored e2e output containing the failing scenario.
- run: ['grep', '-rl', 'configuration_lifecycle', 'docs/program/command-output'] — Find stored e2e output that holds the failing configuration lifecycle check.
- run: ['grep', '-n', '-A', '4', 'configuration lifecycle: after the key is accepted', 'docs/program/command-output/20270101T133213-users-okalistratov-local-share-forgel-ve-exit1.txt'] — Read the failing check detail from the stored e2e output.
- run: ['grep', '-n', '-A', '4', 'configuration lifecycle: after the key is accepted', 'docs/program/command-output/20270101T140504-users-okalistratov-local-share-forgel-ve-exit1.txt'] — Check the other stored failing output for the same check detail.
- run: ['grep', '-c', 'the engine is configured', 'docs/program/command-output/20270101T133213-users-okalistratov-local-share-forgel-ve-exit1.txt'] — Check whether any stored e2e screen shows the client's configured notice.
- run: ['grep', '-n', 'the engine is configured', 'docs/program/command-output/20270101T133213-users-okalistratov-local-share-forgel-ve-exit1.txt'] — Find lines of the e2e output mentioning the configured engine notice.
- run: ['grep', '-o', '[^[]*not configured[^]]*', 'docs/program/command-output/20270101T133213-users-okalistratov-local-share-forgel-ve-exit1.txt'] — See every form of the unconfigured wording that appeared in the declared e2e run.
- run: ['grep', '-n', 'not configured', 'docs/program/command-output/20270101T133213-users-okalistratov-local-share-forgel-ve-exit1.txt'] — List the lines of the declared e2e output that mention an unconfigured engine.
- read_file: tests/e2e/run_client_terminal_e2e.py — Read the configuration scenario constants before adding a notice helper.
- read_file: tests/e2e/run_client_terminal_e2e.py — Confirm the temporary debug print location to remove.
- search_files: def input_frame|def input_content_rows|def screen_lines @ tests/e2e/run_client_terminal_e2e.py — Read the input frame helper for isolating the latest answer block.
- read_file: tests/test_client_terminal_configuration.py — Read the rest of the configuration unit tests to add notice-reading checks in the same style.
- read_file: tests/test_client_terminal_configuration.py — Read the final tests of the configuration test module.
- edit_file: tests/e2e/run_client_terminal_e2e.py — Remove the debug print and read the unconfigured state from the client's state notice instead of every screen line.
- edit_file: tests/e2e/run_client_terminal_e2e.py — Read the unconfigured state from the client's state notice after the key is accepted.
- edit_file: tests/e2e/run_client_terminal_e2e.py — Add the state notice reader the scenario uses to tell the notice from earlier explanations.
- edit_file: tests/test_client_terminal_configuration.py — Add unit checks that the scenario reads the unconfigured state from the state notice and ignores earlier explanations.
- edit_file: tests/test_client_terminal_configuration.py — Describe the added notice-reading check in the module docstring.
- run: ['python3', '-m', 'unittest', 'tests.test_client_terminal_configuration', 'tests.test_client_terminal_gate', 'tests.test_client_terminal_remote'] — Run the task's unit checks after the notice-reader change.
- run: ['python3', '-m', 'py_compile', 'tests/e2e/run_client_terminal_e2e.py'] — Check the scenario file compiles after the edits.
- run: ['python3', '-m', 'forgel.test_wrapper', '--adapter', 'forgel-e2e', '--', 'env', 'FORGEL_E2E_SCENARIOS=configuration_lifecycle', 'PYTHONPATH=src', 'python3', 'tests/e2e/run_client_terminal_e2e.py'] — Verify the configuration lifecycle scenario now passes on the real stack.
- search_files: FORGEL_E2E_DEBUG_SCREEN|DEBUG OPENING|DEBUG CONFIGURED|_state_notice @ tests/e2e/run_client_terminal_e2e.py — Confirm no temporary debug output remains and the state notice helper is used as intended.
- run: ['python3', '-m', 'unittest', 'tests.test_client_terminal_configuration'] — Re-run the configuration unit tests that carry the new notice checks.
