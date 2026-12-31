# Agent Run: Prove configuration from the client and the broken key/endpoint explanation in declared real-terminal scenarios

- Task: `20261231181951_prove-configuration-from-the-client-and-`
- Status: `done`
- Repository: `main`
- Steps: 143
- Finished: 2026-12-31T22:44:10+00:00

## Requirements

- see the task specification below

## Acceptance Criteria

- see the task specification below

## Constraints

- see the task specification below

## Assumptions

- The shared real-terminal run carries a placeholder model key through the bridge so existing scenarios count as configured; every model answer still comes from outside the product.
- The configuration-lifecycle scenario supplies the engine's runtime environment from outside the client through its scenario-owned logged engine launcher and an overlay file, so the client itself never sets environment or configuration files.
- The broken-pair proof uses a local loopback HTTP server as the stand-in for the genuinely external model service, answering the engine's real request with HTTP 401; `models.retries` is used for the stored/outside/default source and reset proof.

## Test Removals

- none

## Context

- Window limit: 1000000 tokens (usable 800000)
- Sessions: 1
- Handoffs: 0
- Model calls: 143
- Estimated input tokens (all calls): 30512427
- Provider input/output tokens: 39066318 / 148950
- Provider cache hit/miss tokens: 38740224 / 326094
- Estimated prompt at the end: 343524 tokens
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

Implemented two new declared real-terminal scenarios and kept the existing terminal proofs truthful under the configured-engine rule.

What changed:
- Added `configuration_lifecycle` and `broken_key_endpoint` to the real-terminal gate, the declared scenario list in `environment.yaml`, and the end-to-end documentation.
- `configuration_lifecycle` drives one continuous installed-client session against a fresh engine with no model key and proves: the unconfigured notice with the model key and actions; the help listing with descriptions and a listed settings action; free text explained as not sent to the model with no model request and the session still usable; a forwarded action refused as unavailable; `/exit` ending an unconfigured session; the model key entered through the client's hidden prompt with no typed character drawn and the engine then reported configured; an ordinary message reaching the model with its answer shown; the secret absent from every terminal screen, answer, stored conversation transcript and input history; the stored source, an outside environment value in force with precedence over the stored value, the stored value shown again once the outside value is gone, and a reset to default that removes the stored value from the engine's own state.
- `broken_key_endpoint` configures a model key and a locally reachable model-service address from the client; the address really receives the engine's `POST /chat/completions` with the presented credential and answers HTTP 401, and the terminal shows the clear pair-failure explanation naming `model.api_key`, `models.base_url` and the address instead of a generic failure, with the session still usable afterwards.
- Configured the shared terminal run's engine with a placeholder model key (answers still supplied by the file bridge), gave the remote-daemon engine its own key, and gave the pick-up scenarios' fresh engines a stored key, so scenarios whose subject is not the unconfigured state keep running against a configured engine without weakening any existing check.
- Added a fresh per-scenario configuration reset and unit checks for the new scenario declarations, the real refusing endpoint, and the setting observation window.

Verified: both new scenarios pass alone and in reversed order together with an existing terminal scenario (`free_text`); `remote_daemon`, `pickup_planning`, and all remaining `pickup_*` scenarios pass; the new unit checks and all 202 `test_client_terminal*` unit tests pass.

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

## Final Test Output

```
running tests.test_client_terminal_configuration.ConfigurationScenarioDeclarationTest.test_both_scenarios_are_declared_in_order
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_configuration.ConfigurationScenarioDeclarationTest.test_both_scenarios_are_declared_in_order", "type": "test_start"}
passed tests.test_client_terminal_configuration.ConfigurationScenarioDeclarationTest.test_both_scenarios_are_declared_in_order (0.004s)
FORGEL_TEST_EVENT {"duration": 0.003612, "status": "passed", "test": "tests.test_client_terminal_configuration.ConfigurationScenarioDeclarationTest.test_both_scenarios_are_declared_in_order", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_configuration.ConfigurationScenarioDeclarationTest.test_each_scenario_is_selected_on_its_own_and_in_another_order", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 7.1e-05, "status": "passed", "test": "tests.test_client_terminal_configuration.ConfigurationScenarioDeclarationTest.test_each_scenario_is_selected_on_its_own_and_in_another_order", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_configuration.ConfigurationScenarioDeclarationTest.test_the_configuration_scenario_manages_its_daemon_lifecycle", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 4.6e-05, "status": "passed", "test": "tests.test_client_terminal_configuration.ConfigurationScenarioDeclarationTest.test_the_configuration_scenario_manages_its_daemon_lifecycle", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_configuration.RefusingEndpointTest.test_it_refuses_a_model_request_with_unauthorized", "type": "test_start"}
running tests.test_client_terminal_configuration.ConfigurationScenarioDeclarationTest.test_each_scenario_is_selected_on_its_own_and_in_another_order
passed tests.test_client_terminal_configuration.ConfigurationScenarioDeclarationTest.test_each_scenario_is_selected_on_its_own_and_in_another_order (0.000s)
running tests.test_client_terminal_configuration.ConfigurationScenarioDeclarationTest.test_the_configuration_scenario_manages_its_daemon_lifecycle
passed tests.test_client_terminal_configuration.ConfigurationScenarioDeclarationTest.test_the_configuration_scenario_manages_its_daemon_lifecycle (0.000s)
running tests.test_client_terminal_configuration.RefusingEndpointTest.test_it_refuses_a_model_request_with_unauthorized
passed tests.test_client_terminal_configuration.RefusingEndpointTest.test_it_refuses_a_model_request_with_unauthorized (0.522s)
running tests.test_client_terminal_configuration.SettingWindowTest.test_the_value_row_is_kept_when_a_closing_notice_names_the_setting
FORGEL_TEST_EVENT {"duration": 0.522118, "status": "passed", "test": "tests.test_client_terminal_configuration.RefusingEndpointTest.test_it_refuses_a_model_request_with_unauthorized", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_configuration.SettingWindowTest.test_the_value_row_is_kept_when_a_closing_notice_names_the_setting", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 6.1e-05, "status": "passed", "test": "tests.test_client_terminal_configuration.SettingWindowTest.test_the_value_row_is_kept_when_a_closing_notice_names_the_setting", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_gate.BridgeStateTest.test_reset_clears_progressive_holds_and_reply_times", "type": "test_start"}
passed tests.test_client_terminal_configuration.SettingWindowTest.test_the_value_row_is_kept_when_a_closing_notice_names_the_setting (0.000s)
running tests.test_client_terminal_gate.BridgeStateTest.test_reset_clears_progressive_holds_and_reply_times
passed tests.test_client_terminal_gate.BridgeStateTest.test_reset_clears_progressive_holds_and_reply_times (0.001s)
running tests.test_client_terminal_gate.BridgeStateTest.test_reset_forgets_requests_and_restores_the_answers
FORGEL_TEST_EVENT {"duration": 0.001238, "status": "passed", "test": "tests.test_client_terminal_gate.BridgeStateTest.test_reset_clears_progressive_holds_and_reply_times", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_gate.BridgeStateTest.test_reset_forgets_requests_and_restores_the_answers", "type": "test_start"}
passed tests.test_client_terminal_gate.BridgeStateTest.test_reset_forgets_requests_and_restores_the_answers (0.000s)
running tests.test_client_terminal_gate.BridgeStateTest.test_the_new_messages_are_answered_deterministically
FORGEL_TEST_EVENT {"duration": 0.000374, "status": "passed", "test": "tests.test_client_terminal_gate.BridgeStateTest.test_reset_forgets_requests_and_restores_the_answers", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_gate.BridgeStateTest.test_the_new_messages_are_answered_deterministically", "type": "test_start"}
passed tests.test_client_terminal_gate.BridgeStateTest.test_the_new_messages_are_answered_deterministically (0.000s)
FORGEL_TEST_EVENT {"duration": 8.7e-05, "status": "passed", "test": "tests.test_client_terminal_gate.BridgeStateTest.test_the_new_messages_are_answered_deterministically", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_gate.DeadDisplayTest.test_a_dead_display_names_the_failure_and_what_it_observed", "type": "test_start"}
running tests.test_client_terminal_gate.DeadDisplayTest.test_a_dead_display_names_the_failure_and_what_it_observed
passed tests.test_client_terminal_gate.DeadDisplayTest.test_a_dead_display_names_the_failure_and_what_it_observed (0.000s)
running tests.test_client_terminal_gate.DisplayReadinessTest.test_a_display_answering_the_handshake_is_ready
FORGEL_TEST_EVENT {"duration": 9.7e-05, "status": "passed", "test": "tests.test_client_terminal_gate.DeadDisplayTest.test_a_dead_display_names_the_failure_and_what_it_observed", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_gate.DisplayReadinessTest.test_a_display_answering_the_handshake_is_ready", "type": "test_start"}
passed tests.test_client_terminal_gate.DisplayReadinessTest.test_a_display_answering_the_handshake_is_ready (0.001s)
running tests.test_client_terminal_gate.DisplayReadinessTest.test_a_display_that_does_not_start_names_it_and_what_xvfb_said
FORGEL_TEST_EVENT {"duration": 0.001071, "status": "passed", "test": "tests.test_client_terminal_gate.DisplayReadinessTest.test_a_display_answering_the_handshake_is_ready", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_gate.DisplayReadinessTest.test_a_display_that_does_not_start_names_it_and_what_xvfb_said", "type": "test_start"}
passed tests.test_client_terminal_gate.DisplayReadinessTest.test_a_display_that_does_not_start_names_it_and_what_xvfb_said (0.001s)
running tests.test_client_terminal_gate.DisplayReadinessTest.test_a_display_that_never_answers_ends_the_probe_within_budget
FORGEL_TEST_EVENT {"duration": 0.001439, "status": "passed", "test": "tests.test_client_terminal_gate.DisplayReadinessTest.test_a_display_that_does_not_start_names_it_and_what_xvfb_said", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_gate.DisplayReadinessTest.test_a_display_that_never_answers_ends_the_probe_within_budget", "type": "test_start"}
passed tests.test_client_terminal_gate.DisplayReadinessTest.test_a_display_that_never_answers_ends_the_probe_within_budget (0.402s)
FORGEL_TEST_EVENT {"duration": 0.402327, "status": "passed", "test": "tests.test_client_terminal_gate.DisplayReadinessTest.test_a_display_that_never_answers_ends_the_probe_within_budget", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_gate.DisplayReadinessTest.test_a_display_that_never_answers_is_stopped_and_cleaned", "type": "test_start"}
running tests.test_client_terminal_gate.DisplayReadinessTest.test_a_display_that_never_answers_is_stopped_and_cleaned
passed tests.test_client_terminal_gate.DisplayReadinessTest.test_a_display_that_never_answers_is_stopped_and_cleaned (0.169s)
FORGEL_TEST_EVENT {"duration": 0.168603, "status": "passed", "test": "tests.test_client_terminal_gate.DisplayReadinessTest.test_a_display_that_never_answers_is_stopped_and_cleaned", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_gate.DisplayReadinessTest.test_a_display_wait_returns_within_its_limit", "type": "test_start"}
running tests.test_client_terminal_gate.DisplayReadinessTest.test_a_display_wait_returns_within_its_limit
passed tests.test_client_terminal_gate.DisplayReadinessTest.test_a_display_wait_returns_within_its_limit (0.326s)
FORGEL_TEST_EVENT {"duration": 0.326103, "status": "passed", "test": "tests.test_client_terminal_gate.DisplayReadinessTest.test_a_display_wait_returns_within_its_limit", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_gate.DisplayReadinessTest.test_a_local_display_names_its_unix_socket", "type": "test_start"}
running tests.test_client_terminal_gate.DisplayReadinessTest.test_a_local_display_names_its_unix_socket
passed tests.test_client_terminal_gate.DisplayReadinessTest.test_a_local_display_names_its_unix_socket (0.000s)
FORGEL_TEST_EVENT {"duration": 8.1e-05, "status": "passed", "test": "tests.test_client_terminal_gate.DisplayReadinessTest.test_a_local_display_names_its_unix_socket", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_gate.DisplayReadinessTest.test_a_run_display_stays_out_of_the_ephemeral_port_range", "type": "test_start"}
running tests.test_client_terminal_gate.DisplayReadinessTest.test_a_run_display_stays_out_of_the_ephemeral_port_range
passed tests.test_client_terminal_gate.DisplayReadinessTest.test_a_run_display_stays_out_of_the_ephemeral_port_range (0.000s)
running tests.test_client_terminal_gate.DisplayReadinessTest.test_a_started_process_output_never_fills_a_pipe
FORGEL_TEST_EVENT {"duration": 0.000101, "status": "passed", "test": "tests.test_client_terminal_gate.DisplayReadinessTest.test_a_run_display_stays_out_of_the_ephemeral_port_range", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_gate.DisplayReadinessTest.test_a_started_process_output_never_fills_a_pipe", "type": "test_start"}
passed tests.test_client_terminal_gate.DisplayReadinessTest.test_a_started_process_output_never_fills_a_pipe (0.047s)
FORGEL_TEST_EVENT {"duration": 0.04722, "status": "passed", "test": "tests.test_client_terminal_gate.DisplayReadinessTest.test_a_started_process_output_never_fills_a_pipe", "type": "test_finish"}
running tests.test_client_terminal_gate.EmptyTaskListReadingTest.test_a_screen_with_tasks_is_not_read_as_empty
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_gate.EmptyTaskListReadingTest.test_a_screen_with_tasks_is_not_read_as_empty", "type": "test_start"}
passed tests.test_client_terminal_gate.EmptyTaskListReadingTest.test_a_screen_with_tasks_is_not_read_as_empty (0.000s)
running tests.test_client_terminal_gate.EmptyTaskListReadingTest.test_the_client_s_empty_task_list_panel_is_read
FORGEL_TEST_EVENT {"duration": 0.000292, "status": "passed", "test": "tests.test_client_terminal_gate.EmptyTaskListReadingTest.test_a_screen_with_tasks_is_not_read_as_empty", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_gate.EmptyTaskListReadingTest.test_the_client_s_empty_task_list_panel_is_read", "type": "test_start"}
passed tests.test_client_terminal_gate.EmptyTaskListReadingTest.test_the_client_s_empty_task_list_panel_is_read (0.000s)
running tests.test_client_terminal_gate.EmptyTaskListReadingTest.test_the_engine_s_no_tasks_statement_is_read
FORGEL_TEST_EVENT {"duration": 0.000192, "status": "passed", "test": "tests.test_client_terminal_gate.EmptyTaskListReadingTest.test_the_client_s_empty_task_list_panel_is_read", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_gate.EmptyTaskListReadingTest.test_the_engine_s_no_tasks_statement_is_read", "type": "test_start"}
passed tests.test_client_terminal_gate.EmptyTaskListReadingTest.test_the_engine_s_no_tasks_statement_is_read (0.000s)
FORGEL_TEST_EVENT {"duration": 5e-05, "status": "passed", "test": "tests.test_client_terminal_gate.EmptyTaskListReadingTest.test_the_engine_s_no_tasks_statement_is_read", "type": "test_finish"}
running tests.test_client_terminal_gate.FixtureTest.test_the_empty_project_holds_no_task_and_has_a_repository
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_gate.FixtureTest.test_the_empty_project_holds_no_task_and_has_a_repository", "type": "test_start"}
passed tests.test_client_terminal_gate.FixtureTest.test_the_empty_project_holds_no_task_and_has_a_repository (0.269s)
FORGEL_TEST_EVENT {"duration": 0.268626, "status": "passed", "test": "tests.test_client_terminal_gate.FixtureTest.test_the_empty_project_holds_no_task_and_has_a_repository", "type": "test_finish"}
running tests.test_client_terminal_gate.FreeTextReadingTest.test_a_task_without_an_action_answer_is_read_as_a_refusal
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_gate.FreeTextReadingTest.test_a_task_without_an_action_answer_is_read_as_a_refusal", "type": "test_start"}
passed tests.test_client_terminal_gate.FreeTextReadingTest.test_a_task_without_an_action_answer_is_read_as_a_refusal (0.000s)
running tests.test_client_terminal_gate.FreeTextReadingTest.test_an_ordinary_answer_is_not_read_as_a_refusal
FORGEL_TEST_EVENT {"duration": 7.7e-05, "status": "passed", "test": "tests.test_client_terminal_gate.FreeTextReadingTest.test_a_task_without_an_action_answer_is_read_as_a_refusal", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_gate.FreeTextReadingTest.test_an_ordinary_answer_is_not_read_as_a_refusal", "type": "test_start"}
passed tests.test_client_terminal_gate.FreeTextReadingTest.test_an_ordinary_answer_is_not_read_as_a_refusal (0.000s)
FORGEL_TEST_EVENT {"duration": 4.7e-05, "status": "passed", "test": "tests.test_client_terminal_gate.FreeTextReadingTest.test_an_ordinary_answer_is_not_read_as_a_refusal", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_gate.MissingCapabilityTest.test_a_missing_terminal_program_is_named", "type": "test_start"}
running tests.test_client_terminal_gate.MissingCapabilityTest.test_a_missing_terminal_program_is_named
passed tests.test_client_terminal_gate.MissingCapabilityTest.test_a_missing_terminal_program_is_named (0.001s)
FORGEL_TEST_EVENT {"duration": 0.000862, "status": "passed", "test": "tests.test_client_terminal_gate.MissingCapabilityTest.test_a_missing_terminal_program_is_named", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_gate.MissingCapabilityTest.test_a_missing_x11_library_is_named", "type": "test_start"}
running tests.test_client_terminal_gate.MissingCapabilityTest.test_a_missing_x11_library_is_named
passed tests.test_client_terminal_gate.MissingCapabilityTest.test_a_missing_x11_library_is_named (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000214, "status": "passed", "test": "tests.test_client_terminal_gate.MissingCapabilityTest.test_a_missing_x11_library_is_named", "type": "test_finish"}
running tests.test_client_terminal_gate.ProcessCleanupTest.test_a_leftover_process_is_found_and_cleared
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_gate.ProcessCleanupTest.test_a_leftover_process_is_found_and_cleared", "type": "test_start"}
passed tests.test_client_terminal_gate.ProcessCleanupTest.test_a_leftover_process_is_found_and_cleared (0.224s)
FORGEL_TEST_EVENT {"duration": 0.224358, "status": "passed", "test": "tests.test_client_terminal_gate.ProcessCleanupTest.test_a_leftover_process_is_found_and_cleared", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_gate.ProcessCleanupTest.test_a_terminated_session_ends_the_leader_and_its_children", "type": "test_start"}
running tests.test_client_terminal_gate.ProcessCleanupTest.test_a_terminated_session_ends_the_leader_and_its_children
passed tests.test_client_terminal_gate.ProcessCleanupTest.test_a_terminated_session_ends_the_leader_and_its_children (0.267s)
FORGEL_TEST_EVENT {"duration": 0.267198, "status": "passed", "test": "tests.test_client_terminal_gate.ProcessCleanupTest.test_a_terminated_session_ends_the_leader_and_its_children", "type": "test_finish"}
running tests.test_client_terminal_gate.QuestionListProgressTest.test_a_remaining_count_without_the_position_is_not_enough
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_gate.QuestionListProgressTest.test_a_remaining_count_without_the_position_is_not_enough", "type": "test_start"}
passed tests.test_client_terminal_gate.QuestionListProgressTest.test_a_remaining_count_without_the_position_is_not_enough (0.000s)
running tests.test_client_terminal_gate.QuestionListProgressTest.test_a_total_alone_is_not_the_position_and_remaining
passed tests.test_client_terminal_gate.QuestionListProgressTest.test_a_total_alone_is_not_the_position_and_remaining (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000393, "status": "passed", "test": "tests.test_client_terminal_gate.QuestionListProgressTest.test_a_remaining_count_without_the_position_is_not_enough", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_gate.QuestionListProgressTest.test_a_total_alone_is_not_the_position_and_remaining", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 7e-05, "status": "passed", "test": "tests.test_client_terminal_gate.QuestionListProgressTest.test_a_total_alone_is_not_the_position_and_remaining", "type": "test_finish"}
running tests.test_client_terminal_gate.QuestionListProgressTest.test_the_live_list_states_the_position_and_how_many_remain
passed tests.test_client_terminal_gate.QuestionListProgressTest.test_the_live_list_states_the_position_and_how_many_remain (0.000s)
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_gate.QuestionListProgressTest.test_the_live_list_states_the_position_and_how_many_remain", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 6.2e-05, "status": "passed", "test": "tests.test_client_terminal_gate.QuestionListProgressTest.test_the_live_list_states_the_position_and_how_many_remain", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_gate.ScenarioDeclarationTest.test_an_unknown_scenario_is_refused", "type": "test_start"}
running tests.test_client_terminal_gate.ScenarioDeclarationTest.test_an_unknown_scenario_is_refused
passed tests.test_client_terminal_gate.ScenarioDeclarationTest.test_an_unknown_scenario_is_refused (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000104, "status": "passed", "test": "tests.test_client_terminal_gate.ScenarioDeclarationTest.test_an_unknown_scenario_is_refused", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_gate.ScenarioDeclarationTest.test_every_declared_scenario_is_an_executable_step", "type": "test_start"}
running tests.test_client_terminal_gate.ScenarioDeclarationTest.test_every_declared_scenario_is_an_executable_step
passed tests.test_client_terminal_gate.ScenarioDeclarationTest.test_every_declared_scenario_is_an_executable_step (0.000s)
running tests.test_client_terminal_gate.ScenarioDeclarationTest.test_the_declaration_matches_the_gate_scenarios_in_order
FORGEL_TEST_EVENT {"duration": 0.000461, "status": "passed", "test": "tests.test_client_terminal_gate.ScenarioDeclarationTest.test_every_declared_scenario_is_an_executable_step", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_gate.ScenarioDeclarationTest.test_the_declaration_matches_the_gate_scenarios_in_order", "type": "test_start"}
passed tests.test_client_terminal_gate.ScenarioDeclarationTest.test_the_declaration_matches_the_gate_scenarios_in_order (0.002s)
running tests.test_client_terminal_gate.ScenarioDeclarationTest.test_the_release_scenarios_are_declared_and_no_unstable_one_is
FORGEL_TEST_EVENT {"duration": 0.001554, "status": "passed", "test": "tests.test_client_terminal_gate.ScenarioDeclarationTest.test_the_declaration_matches_the_gate_scenarios_in_order", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_gate.ScenarioDeclarationTest.test_the_release_scenarios_are_declared_and_no_unstable_one_is", "type": "test_start"}
passed tests.test_client_terminal_gate.ScenarioDeclarationTest.test_the_release_scenarios_are_declared_and_no_unstable_one_is (0.001s)
FORGEL_TEST_EVENT {"duration": 0.001202, "status": "passed", "test": "tests.test_client_terminal_gate.ScenarioDeclarationTest.test_the_release_scenarios_are_declared_and_no_unstable_one_is", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_gate.ScenarioSelectionTest.test_a_selection_sets_the_order_it_runs_in", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 6.2e-05, "status": "passed", "test": "tests.test_client_terminal_gate.ScenarioSelectionTest.test_a_selection_sets_the_order_it_runs_in", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_gate.ScenarioSelectionTest.test_an_empty_selection_is_the_whole_declared_set", "type": "test_start"}
running tests.test_client_terminal_gate.ScenarioSelectionTest.test_a_selection_sets_the_order_it_runs_in
passed tests.test_client_terminal_gate.ScenarioSelectionTest.test_a_selection_sets_the_order_it_runs_in (0.000s)
running tests.test_client_terminal_gate.ScenarioSelectionTest.test_an_empty_selection_is_the_whole_declared_set
passed tests.test_client_terminal_gate.ScenarioSelectionTest.test_an_empty_selection_is_the_whole_declared_set (0.000s)
FORGEL_TEST_EVENT {"duration": 4.5e-05, "status": "passed", "test": "tests.test_client_terminal_gate.ScenarioSelectionTest.test_an_empty_selection_is_the_whole_declared_set", "type": "test_finish"}
running tests.test_client_terminal_gate.StateResetTest.test_the_snapshot_restores_changes_additions_and_removals
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_gate.StateResetTest.test_the_snapshot_restores_changes_additions_and_removals", "type": "test_start"}
passed tests.test_client_terminal_gate.StateResetTest.test_the_snapshot_restores_changes_additions_and_removals (0.006s)
FORGEL_TEST_EVENT {"duration": 0.005638, "status": "passed", "test": "tests.test_client_terminal_gate.StateResetTest.test_the_snapshot_restores_changes_additions_and_removals", "type": "test_finish"}
running tests.test_client_terminal_gate.TerminalWaitBoundTest.test_a_wait_returns_as_soon_as_the_screen_appears
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_gate.TerminalWaitBoundTest.test_a_wait_returns_as_soon_as_the_screen_appears", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 8.6e-05, "status": "passed", "test": "tests.test_client_terminal_gate.TerminalWaitBoundTest.test_a_wait_returns_as_soon_as_the_screen_appears", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_gate.TerminalWaitBoundTest.test_a_wait_that_times_out_returns_the_last_screen_promptly", "type": "test_start"}
passed tests.test_client_terminal_gate.TerminalWaitBoundTest.test_a_wait_returns_as_soon_as_the_screen_appears (0.000s)
running tests.test_client_terminal_gate.TerminalWaitBoundTest.test_a_wait_that_times_out_returns_the_last_screen_promptly
passed tests.test_client_terminal_gate.TerminalWaitBoundTest.test_a_wait_that_times_out_returns_the_last_screen_promptly (0.207s)
FORGEL_TEST_EVENT {"duration": 0.206921, "status": "passed", "test": "tests.test_client_terminal_gate.TerminalWaitBoundTest.test_a_wait_that_times_out_returns_the_last_screen_promptly", "type": "test_finish"}
running tests.test_client_terminal_remote.LocalAccessTest.test_a_fresh_home_has_no_local_access_record
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_remote.LocalAccessTest.test_a_fresh_home_has_no_local_access_record", "type": "test_start"}
passed tests.test_client_terminal_remote.LocalAccessTest.test_a_fresh_home_has_no_local_access_record (0.001s)
FORGEL_TEST_EVENT {"duration": 0.001082, "status": "passed", "test": "tests.test_client_terminal_remote.LocalAccessTest.test_a_fresh_home_has_no_local_access_record", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_remote.LocalAccessTest.test_a_local_credential_counts_as_a_record", "type": "test_start"}
running tests.test_client_terminal_remote.LocalAccessTest.test_a_local_credential_counts_as_a_record
passed tests.test_client_terminal_remote.LocalAccessTest.test_a_local_credential_counts_as_a_record (0.001s)
FORGEL_TEST_EVENT {"duration": 0.000766, "status": "passed", "test": "tests.test_client_terminal_remote.LocalAccessTest.test_a_local_credential_counts_as_a_record", "type": "test_finish"}
running tests.test_client_terminal_remote.LoopbackTest.test_loopback_addresses_are_recognised
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_remote.LoopbackTest.test_loopback_addresses_are_recognised", "type": "test_start"}
passed tests.test_client_terminal_remote.LoopbackTest.test_loopback_addresses_are_recognised (0.000s)
running tests.test_client_terminal_remote.LoopbackTest.test_the_remote_fixture_names_are_distinct
FORGEL_TEST_EVENT {"duration": 0.000228, "status": "passed", "test": "tests.test_client_terminal_remote.LoopbackTest.test_loopback_addresses_are_recognised", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_remote.LoopbackTest.test_the_remote_fixture_names_are_distinct", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 4.6e-05, "status": "passed", "test": "tests.test_client_terminal_remote.LoopbackTest.test_the_remote_fixture_names_are_distinct", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_remote.MissingRemotePieceTest.test_an_ordinary_session_screen_names_no_missing_piece", "type": "test_start"}
passed tests.test_client_terminal_remote.LoopbackTest.test_the_remote_fixture_names_are_distinct (0.000s)
running tests.test_client_terminal_remote.MissingRemotePieceTest.test_an_ordinary_session_screen_names_no_missing_piece
passed tests.test_client_terminal_remote.MissingRemotePieceTest.test_an_ordinary_session_screen_names_no_missing_piece (0.001s)
running tests.test_client_terminal_remote.MissingRemotePieceTest.test_the_missing_address_is_named
FORGEL_TEST_EVENT {"duration": 0.000684, "status": "passed", "test": "tests.test_client_terminal_remote.MissingRemotePieceTest.test_an_ordinary_session_screen_names_no_missing_piece", "type": "test_finish"}
passed tests.test_client_terminal_remote.MissingRemotePieceTest.test_the_missing_address_is_named (0.000s)
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_remote.MissingRemotePieceTest.test_the_missing_address_is_named", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 9.6e-05, "status": "passed", "test": "tests.test_client_terminal_remote.MissingRemotePieceTest.test_the_missing_address_is_named", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_remote.MissingRemotePieceTest.test_the_missing_token_is_named", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 5.7e-05, "status": "passed", "test": "tests.test_client_terminal_remote.MissingRemotePieceTest.test_the_missing_token_is_named", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_remote.ProtectedChannelTest.test_a_verified_forwarded_connection_holds", "type": "test_start"}
running tests.test_client_terminal_remote.MissingRemotePieceTest.test_the_missing_token_is_named
passed tests.test_client_terminal_remote.MissingRemotePieceTest.test_the_missing_token_is_named (0.000s)
running tests.test_client_terminal_remote.ProtectedChannelTest.test_a_verified_forwarded_connection_holds
passed tests.test_client_terminal_remote.ProtectedChannelTest.test_a_verified_forwarded_connection_holds (0.000s)
FORGEL_TEST_EVENT {"duration": 0.00012, "status": "passed", "test": "tests.test_client_terminal_remote.ProtectedChannelTest.test_a_verified_forwarded_connection_holds", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_remote.ProtectedChannelTest.test_an_unverified_or_plain_path_does_not_hold", "type": "test_start"}
running tests.test_client_terminal_remote.ProtectedChannelTest.test_an_unverified_or_plain_path_does_not_hold
passed tests.test_client_terminal_remote.ProtectedChannelTest.test_an_unverified_or_plain_path_does_not_hold (0.000s)
FORGEL_TEST_EVENT {"duration": 7.3e-05, "status": "passed", "test": "tests.test_client_terminal_remote.ProtectedChannelTest.test_an_unverified_or_plain_path_does_not_hold", "type": "test_finish"}
running tests.test_client_terminal_remote.RefusalTest.test_an_ordinary_answer_is_not_a_refusal
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_remote.RefusalTest.test_an_ordinary_answer_is_not_a_refusal", "type": "test_start"}
passed tests.test_client_terminal_remote.RefusalTest.test_an_ordinary_answer_is_not_a_refusal (0.000s)
FORGEL_TEST_EVENT {"duration": 5.2e-05, "status": "passed", "test": "tests.test_client_terminal_remote.RefusalTest.test_an_ordinary_answer_is_not_a_refusal", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_remote.RefusalTest.test_refusal_statements_are_recognised", "type": "test_start"}
running tests.test_client_terminal_remote.RefusalTest.test_refusal_statements_are_recognised
passed tests.test_client_terminal_remote.RefusalTest.test_refusal_statements_are_recognised (0.000s)
FORGEL_TEST_EVENT {"duration": 8.3e-05, "status": "passed", "test": "tests.test_client_terminal_remote.RefusalTest.test_refusal_statements_are_recognised", "type": "test_finish"}
running tests.test_client_terminal_remote.RemoteEngineUseTest.test_a_lifecycle_or_forbidden_invocation_does_not_hold
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_remote.RemoteEngineUseTest.test_a_lifecycle_or_forbidden_invocation_does_not_hold", "type": "test_start"}
passed tests.test_client_terminal_remote.RemoteEngineUseTest.test_a_lifecycle_or_forbidden_invocation_does_not_hold (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000304, "status": "passed", "test": "tests.test_client_terminal_remote.RemoteEngineUseTest.test_a_lifecycle_or_forbidden_invocation_does_not_hold", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_remote.RemoteEngineUseTest.test_a_version_report_only_holds", "type": "test_start"}
running tests.test_client_terminal_remote.RemoteEngineUseTest.test_a_version_report_only_holds
passed tests.test_client_terminal_remote.RemoteEngineUseTest.test_a_version_report_only_holds (0.000s)
FORGEL_TEST_EVENT {"duration": 5.3e-05, "status": "passed", "test": "tests.test_client_terminal_remote.RemoteEngineUseTest.test_a_version_report_only_holds", "type": "test_finish"}
running tests.test_client_terminal_remote.RemoteScenarioDeclarationTest.test_the_remote_scenario_is_declared_and_executable
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_remote.RemoteScenarioDeclarationTest.test_the_remote_scenario_is_declared_and_executable", "type": "test_start"}
passed tests.test_client_terminal_remote.RemoteScenarioDeclarationTest.test_the_remote_scenario_is_declared_and_executable (0.003s)
running tests.test_client_terminal_remote.RemoteScenarioDeclarationTest.test_the_remote_scenario_runs_on_its_own_and_in_order
FORGEL_TEST_EVENT {"duration": 0.002535, "status": "passed", "test": "tests.test_client_terminal_remote.RemoteScenarioDeclarationTest.test_the_remote_scenario_is_declared_and_executable", "type": "test_finish"}
passed tests.test_client_terminal_remote.RemoteScenarioDeclarationTest.test_the_remote_scenario_runs_on_its_own_and_in_order (0.000s)
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_remote.RemoteScenarioDeclarationTest.test_the_remote_scenario_runs_on_its_own_and_in_order", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 7e-05, "status": "passed", "test": "tests.test_client_terminal_remote.RemoteScenarioDeclarationTest.test_the_remote_scenario_runs_on_its_own_and_in_order", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_remote.SecretTest.test_a_secret_in_any_observation_is_detected", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 5.3e-05, "status": "passed", "test": "tests.test_client_terminal_remote.SecretTest.test_a_secret_in_any_observation_is_detected", "type": "test_finish"}
running tests.test_client_terminal_remote.SecretTest.test_a_secret_in_any_observation_is_detected
passed tests.test_client_terminal_remote.SecretTest.test_a_secret_in_any_observation_is_detected (0.000s)

----------------------------------------------------------------------
Ran 55 tests in 2.463s

OK
FORGEL_TEST_EVENT {"failed": 0, "passed": 55, "skipped": 0, "status": "passed", "terminated": 0, "type": "summary"}

```

## Actions

- read_file: tests/e2e/README.md — read end-to-end documentation
- search_files: settings|config|unconfigured @ tests/e2e — locate existing settings or config e2e coverage
- read_file: environment.yaml — see declared e2e commands and scenarios
- search_files: def scenario_|SCENARIOS|scenario_names|choices=|--scenario @ tests/e2e/run_client_terminal_e2e.py — find scenario structure in terminal e2e driver
- read_file: tests/e2e/run_client_terminal_e2e.py — read header, scenario declarations and helpers
- read_file: tests/e2e/run_client_terminal_e2e.py — read scenario list and scenario selection
- read_file: tests/e2e/run_client_terminal_e2e.py — read scenario selection function
- read_file: src/forgel/api_settings.py — understand engine settings API delivered by other tasks
- read_file: src/forgel/settings.py — read engine settings catalog
- read_file: src/forgel/secrets.py — read secret store behaviour
- list_files — inspect program artifacts for release tasks and state
- search_files: settings|configuration|unconfigured|broken @ docs/program/specs 202612311*.md — find sibling task specs in this release
- bash: ls docs/program && ls docs/program/specs | tail -30 — list program artifacts and specs
- run: ['ls', 'docs/program'] — list program artifacts
- run: ['ls', 'docs/program/specs'] — list specs in this release
- run: ['bash', '-lc', "python3 - <<'EOF'\nfrom pathlib import Path\nfor n in ['20261231181951_show-the-unconfigured-engine-state-and-t.md','20261231181951_report-the-configured-state-and-explain-.md','20261231181951_add-the-forgel-code-configuration-comman.md','20261231181951_add-a-working-help-command-and-an-exit-c.md']:\n    p=Path('docs/program/specs')/n\n    print('='*30,n)\n    print(p.read_text()[:12000])\nEOF"] — read sibling task specs for product behavior contracts
- read_file: docs/program/specs/20261231181951_show-the-unconfigured-engine-state-and-t.md — read unconfigured state behavior spec
- read_file: docs/program/specs/20261231181951_report-the-configured-state-and-explain-.md — read configured state and broken-pair spec
- read_file: docs/program/specs/20261231181951_add-the-forgel-code-configuration-comman.md — read client configuration command spec
- read_file: docs/program/specs/20261231181951_add-a-working-help-command-and-an-exit-c.md — read client help command spec
- search_files: /config|/help|/exit|model key|broken|unconfigured|not configured @ docs — find documented client configuration and unconfigured behaviour
- search_files: /config|unconfigured|not configured|settings-list|settings-set|settings-unset|broken|one of the two @ src/forgel — find engine strings for configuration state and broken pair
- search_files: /config|unconfigured|not configured|settings|secret @ tests/test_client_terminal_behaviours.py — see client terminal test expectations
- search_files: /config|unconfigured|not configured|settings|secret @ tests/test_client_terminal_verify.py — see client verification tests
- search_files: /config|unconfigured|not configured|settings|secret @ tests/e2e/terminal_driver.py — see terminal e2e driver fixtures
- read_file: tests/e2e/run_client_terminal_e2e.py — read fixture setup and engine environment preparation
- read_file: tests/e2e/run_client_terminal_e2e.py — read main runner and scenario dispatch
- search_files: ^    def |^def |if name ==|elif name ==|requested @ tests/e2e/run_client_terminal_e2e.py — map methods and scenario dispatch
- read_file: tests/e2e/run_client_terminal_e2e.py — read scenario loop and checks
- read_file: tests/e2e/run_client_terminal_e2e.py — read rest of scenario loop and main
- read_file: tests/e2e/run_client_terminal_e2e.py — read tail of run_gate and main
- read_file: tests/e2e/run_client_terminal_e2e.py — read engine daemon preparation and checks before scenarios
- search_files: model\.api_key|model-key|API_KEY|base_url|FORGEL_MODEL @ src/forgel/settings.py — find model key setting aliases and related settings
- read_file: src/forgel/settings.py — read configuration report and resolution behaviour
- read_file: docs/program/state.md — check release task statuses and current state
- run: ['ls', 'docs/program/tasks'] — list task records to see status
- read_file: docs/program/tasks/20261231181951_prove-configuration-from-the-client-and-.json — read our task record including declared e2e scope
- read_file: docs/program/tasks/20261231181951_show-the-unconfigured-engine-state-and-t.json — check sibling client task status
- read_file: docs/program/tasks/20261231181951_add-the-forgel-code-configuration-comman.json — check client config task status
- read_file: docs/program/tasks/20261231181951_add-a-working-help-command-and-an-exit-c.json — check client help task status
- read_file: docs/program/tasks/20261231181951_prove-configuration-from-the-client-and-.json — read our task's e2e scope and status
- search_files: "e2e"|"status"|"scenarios"|"files_changed"|"summary" @ docs/program/tasks/20261231181951_prove-configuration-from-the-client-and-.json — find e2e scope and status in task record
- search_files: "scenarios"|"status" @ docs/program/tasks/20261231181951_report-the-configured-state-and-explain-.json — check engine sibling task status and e2e scope
- read_file: docs/program/tasks/20261231181951_prove-configuration-from-the-client-and-.json — read tail of our task record
- search_files: api_key|model_key|FORGEL_MODEL|secret|unconfigured|/config|/help|settings|configured @ tests/e2e/run_client_terminal_e2e.py — find any existing configuration support in terminal e2e driver
- search_files: api_key|FORGEL_MODEL|secret|configured|bridge @ tests/e2e/terminal_driver.py — understand Bridge and model answer mechanism
- read_file: docs/program/tasks/20261231181951_add-the-forgel-code-configuration-comman.json — read client configuration implementation summary
- read_file: docs/program/tasks/20261231181951_show-the-unconfigured-engine-state-and-t.json — read client unconfigured-state implementation summary
- read_file: docs/program/tasks/20261231181951_add-a-working-help-command-and-an-exit-c.json — read client help implementation summary
- search_files: run_client_terminal_e2e|SCENARIOS|configuration_lifecycle|broken_key_endpoint @ tests — find tests guarding the terminal e2e gate
- read_file: docs/install.md — read documented client configuration behavior
- read_file: docs/engine-behaviour.md — read documented configuration state and broken-pair explanation
- read_file: tests/test_client_terminal_gate.py — read gate test constraints on SCENARIOS and environment.yaml
- read_file: tests/test_client_terminal_remote.py — read remote scenario tests
- read_file: tests/e2e/README.md — read terminal gate documentation section
- search_files: def pickup_|ISOLATED_DAEMON|_isolated|daemon.*ensure|start_daemon|FORGEL_HOME @ tests/e2e/run_client_terminal_e2e.py — locate isolated daemon scenario helpers
- read_file: tests/e2e/run_client_terminal_e2e.py — read remote daemon scenario setup
- read_file: tests/e2e/run_client_terminal_e2e.py — read pickup scenario setup and env
- read_file: tests/e2e/run_client_terminal_e2e.py — read pickup scenarios
- search_files: FORGEL_MODEL_API_KEY|FORGEL_MODEL_MODE|FORGEL_MODEL_BRIDGE_DIR|def _env|env = @ tests/e2e/run_release_session_e2e.py — see how release session scenario env is built for pickup scenarios
- search_files: configuration_report|not configured @ src/forgel — find where engine gates work on configuration state
- search_files: FORGEL_MODEL_API_KEY|model.api_key @ tests — see existing test expectations around model key
- read_file: tests/e2e/run_release_session_e2e.py — read release session environment builder
- read_file: tests/e2e/run_release_session_e2e.py — see environment assertions in release session e2e
- search_files: class OwnerMessageRun|def start_daemon|def close\(|environment @ tests/e2e/run_release_session_e2e.py — find OwnerMessageRun daemon env
- read_file: tests/e2e/run_release_session_e2e.py — read OwnerMessageRun daemon start implementation
- read_file: tests/e2e/client_path.py — understand client-daemon lifecycle and invocation judging
- search_files: daemon.*ensure|ensure|DAEMON_LIFECYCLE|start @ tests/e2e/client_path.py — see how daemon ensure calls are judged
- read_file: tests/e2e/client_path.py — read one-local-daemon judgement
- search_files: ISOLATED_DAEMON_SCENARIOS @ tests — check tests referencing isolated daemon scenarios set
- search_files: def _engine_command|def hold_engine_daemon|def engine_status_of|def local_running @ tests/e2e/run_client_terminal_e2e.py — find helper commands used by scenarios
- read_file: tests/e2e/run_client_terminal_e2e.py — read daemon hold helper
- read_file: tests/e2e/run_client_terminal_e2e.py — read Steps helpers _engine_command and session helpers
- search_files: ^    def _session|^    def _prompted|^    def _still|^    def _at_prompt|^    def _type|^    def _run|^    def _screen|^    def _wait @ tests/e2e/run_client_terminal_e2e.py — find terminal session helpers in Steps
- read_file: tests/e2e/run_client_terminal_e2e.py — read session launch and prompt helpers
- read_file: tests/e2e/run_client_terminal_e2e.py — read prompt/command helpers used by scenarios
- search_files: ^    def (free_text|command|slash|hand_typed|startup_identity|_verification_values|session_exit)\b @ tests/e2e/run_client_terminal_e2e.py — locate simple scenarios to model new ones after
- read_file: tests/e2e/run_client_terminal_e2e.py — read unique verification values helper
- read_file: tests/e2e/run_client_terminal_e2e.py — read free_text scenario as model for interactive steps
- read_file: tests/e2e/run_client_terminal_e2e.py — read slash scenario for command entry via suggestions
- read_file: tests/e2e/run_client_terminal_e2e.py — read hand_typed scenario
- read_file: tests/e2e/run_client_terminal_e2e.py — read command scenario for typed forwarded command
- search_files: def _ready|def _suggestions|def _wait_list|def _type_command|def _run_command @ tests/e2e/run_client_terminal_e2e.py — read command helper and ready helper
- read_file: tests/e2e/run_client_terminal_e2e.py — read suggestions/wait_list helpers
- read_file: tests/e2e/run_client_terminal_e2e.py — read wait/ask/ready helpers
- search_files: ^COMMAND =|^COMMAND_ANSWER|^HAND_COMMAND|^PROMPT =|^WORKING|^LEAVE|EXIT_PHRASE @ tests/e2e/run_client_terminal_e2e.py — see command constants and prompt
- read_file: tests/e2e/run_client_terminal_e2e.py — read session_exit scenario to see exit command behaviour
- run: ['python3', '-c', "import os,shutil; print('Xvfb', shutil.which('Xvfb')); print('xterm', shutil.which('xterm')); print('code env', os.environ.get('FORGEL_REPO_CODE')); print('sdk env', os.environ.get('FORGEL_REPO_SDK')); print('exists', os.path.isdir(os.path.join(os.getcwd(),'..','code')))"] — check whether real-terminal e2e stack and sibling repos are available
- run: ['python3', '-m', 'unittest', 'tests.test_client_terminal_gate'] — confirm current gate declaration tests pass before changes
- read_file: src/forgel/settings.py — read Entry as_dict and settings entry fields
- search_files: class Entry|def as_dict|def describe|source @ src/forgel/settings.py — see entry serialization and source naming
- read_file: docs/daemon-api.md — read settings API contract and source values
- run: ['ls', '../code'] — locate the sibling client repository used by the declared e2e gate
- run: ['ls', '../sdk'] — locate the sibling SDK repository used by the declared e2e gate
- search_files: not configured|/config|unconfigured|not sent to the model|model.api_key|environment|stored|default|Reset|reset|secret|Enter @ ../code/forgel_code — read client unconfigured and configuration UI contract needed by the scenarios
- search_files: not configured|/config|/help|/exit|model.api_key|secret|source|reset @ ../code/README.md — read client documentation of configuration and session commands
- run: ['python3', '-m', 'forgel.test_wrapper', '--adapter', 'forgel-e2e', '--', 'env', 'FORGEL_E2E_SCENARIOS=startup_identity', 'PYTHONPATH=src', 'python3', 'tests/e2e/run_client_terminal_e2e.py'] — observe current installed client on a real terminal against the engine before editing scenarios
- run: ['python3', '-m', 'forgel.test_wrapper', '--adapter', 'forgel-e2e', '--', 'env', 'FORGEL_E2E_SCENARIOS=free_text', 'PYTHONPATH=src', 'python3', 'tests/e2e/run_client_terminal_e2e.py'] — observe current session screen and whether unconfigured state already appears
- search_files: ^(COMMAND|COMMAND_ANSWER|FREE_TEXT|PROMPT|SEND_TIMEOUT|WORKING|SLOW_MESSAGE|ACTIVITY_MESSAGE|LIVE_MESSAGE|MESSAGE|ANSWER)\b @ tests/e2e/run_client_terminal_e2e.py — find command and response constants
- search_files: COMMAND =|COMMAND_ANSWER =|MESSAGE =|ANSWER =|PROMPT =|SEND_TIMEOUT =|WORKING = @ tests/e2e/run_client_terminal_e2e.py — find constants definitions
- search_files: COMMAND|MESSAGE|ANSWER|PROMPT|WORKING|SEND_TIMEOUT @ tests/e2e/terminal_driver.py — find terminal driver shared constants
- read_file: tests/e2e/terminal_driver.py — read Bridge file protocol to add new scenario messages
- read_file: tests/e2e/terminal_driver.py — read Bridge reply matching rules
- search_files: ^    def (type|press|kill_line|ended|screen|wait_for|paste|type_character|select|band|copy|close)\b @ tests/e2e/terminal_driver.py — read Terminal interaction API available to the scenario
- search_files: def type\(|def press\(|def kill_line|def ended|def screen\(|def wait_for @ tests/e2e/terminal_driver.py — read Terminal methods implementation details
- read_file: tests/e2e/terminal_driver.py — read key typing and screen methods
- read_file: src/forgel/conversation.py — find where the engine stores the conversation transcript
- search_files: conversation|transcript|history|FORGEL_CODE_HOME @ tests/e2e/run_client_terminal_e2e.py — see how existing scenario inspects client/engine conversation storage
- read_file: src/forgel/settings.py — read model address and model name catalog defaults
- read_file: src/forgel/settings.py — read model name setting definition and default
- read_file: tests/e2e/client_path.py — read engine wrapper and call log handling for isolated homes
- search_files: endpoint_record_path|daemon.endpoint|daemon.token|def stop|def ensure @ src/forgel — see daemon restart effect on endpoint and token files
- search_files: CREDENTIAL_FILE|ENDPOINT_FILE|unlink|write_private @ src/forgel/daemon_http.py — see whether daemon access files survive restart
- search_files: def ensure_daemon|def stop_daemon @ src/forgel/daemon.py — read daemon ensure/stop lifecycle
- read_file: src/forgel/daemon_http.py — read access file writing behaviour
- read_file: src/forgel/daemon.py — read daemon ensure behaviour when already running
- search_files: def _daemon_spawn_environment @ src/forgel/daemon.py — see daemon spawn environment propagation
- read_file: src/forgel/daemon.py — read daemon spawn env
- read_file: tests/e2e/run_client_terminal_e2e.py — read helpers for input window text and suggestions
- search_files: def _frame_rows|def _input @ tests/e2e/run_client_terminal_e2e.py — find frame row helper
- read_file: tests/e2e/run_client_terminal_e2e.py — read input content helper
- read_file: tests/e2e/run_client_terminal_e2e.py — read frame rows helper
- read_file: tests/e2e/run_client_terminal_e2e.py — read _client_home helper
- read_file: src/forgel/model.py — read exact broken key/endpoint explanation from engine
- read_file: src/forgel/model.py — read engine HTTP failure classification and base_url/key resolution
- search_files: def folder_project @ tests/e2e/run_client_terminal_e2e.py — see how a fresh client home picks the project from the folder
- read_file: tests/e2e/run_client_terminal_e2e.py — read folder_project scenario
- read_file: tests/e2e/run_client_terminal_e2e.py — read pickup scenario runner flow for configured engine preparation
- read_file: tests/e2e/run_client_terminal_e2e.py — see callable runner path in pickup helper
- read_file: src/forgel/model.py — read model mode selection and configured key/base_url resolution
- read_file: src/forgel/model.py — read model client factory for mode auto and stored key/base_url
- read_file: tests/e2e/client_path.py — see how daemon_pids matches home path tokens
- read_file: tests/e2e/run_client_terminal_e2e.py — read secret leak helper semantics
- read_file: environment.yaml — read declared e2e command and scenario lists to update
- search_files: def scenarios|def commands|e2e_scenarios @ src/forgel/environment.py — understand environment.yaml scenario declaration parsing
- search_files: FORGEL_E2E_SCENARIOS|scenario|Scenario|selected|declared @ tests/e2e/README.md — locate scenario selection documentation to update
- read_file: tests/e2e/README.md — read remainder of client terminal gate documentation
- read_file: tests/e2e/README.md — read terminal gate isolation and scenario selection documentation
- read_file: tests/e2e/run_client_terminal_e2e.py — find insertion point for new scenario methods
- edit_file: tests/e2e/run_client_terminal_e2e.py — add standard-library HTTP server and threading for the locally reachable refusing endpoint
- edit_file: tests/e2e/run_client_terminal_e2e.py — inspect the engine's own stored configuration and workspace files in the new scenarios
- edit_file: tests/e2e/run_client_terminal_e2e.py — declare scenario constants and daemon-managed scenario membership
- edit_file: tests/e2e/run_client_terminal_e2e.py — declare the two new named real-terminal scenarios
- edit_file: tests/e2e/run_client_terminal_e2e.py — give the shared run an engine that counts as configured
- edit_file: tests/e2e/run_client_terminal_e2e.py — reset the run engine's stored configuration between scenarios for order independence
- edit_file: tests/e2e/run_client_terminal_e2e.py — keep the pick-up scenarios' terminal sessions on a configured engine
- edit_file: tests/e2e/run_client_terminal_e2e.py — keep the remote-daemon scenario's terminal session on a configured engine
- edit_file: tests/e2e/run_client_terminal_e2e.py — add the locally reachable endpoint that answers a model request with a credential refusal
- read_file: tests/e2e/terminal_driver.py — read Terminal.ended to check the client process is alive
- edit_file: tests/e2e/run_client_terminal_e2e.py — implement the configuration-lifecycle and broken key/endpoint real-terminal scenarios
- edit_file: environment.yaml — declare the two new scenarios as selectable members of the end-to-end set
- edit_file: tests/e2e/README.md — document how the new scenarios are selected
- edit_file: tests/e2e/README.md — document the two new scenarios, what each proves and their isolation
- run: ['python3', '-m', 'py_compile', 'tests/e2e/run_client_terminal_e2e.py'] — check the edited driver compiles
- run: ['python3', '-m', 'unittest', 'tests.test_client_terminal_gate', 'tests.test_client_terminal_remote'] — verify the declared scenario list matches environment.yaml and gate tests
- run: ['python3', '-m', 'forgel.test_wrapper', '--adapter', 'forgel-e2e', '--', 'env', 'FORGEL_E2E_SCENARIOS=configuration_lifecycle', 'PYTHONPATH=src', 'python3', 'tests/e2e/run_client_terminal_e2e.py'] — run the new configuration-lifecycle real-terminal scenario to observe and fix its checks
- edit_file: tests/e2e/run_client_terminal_e2e.py — observe the client's actual override rendering and wait for the stored change in the engine
- edit_file: tests/e2e/run_client_terminal_e2e.py — observe the reset rendering when its check fails
- run: ['python3', '-m', 'forgel.test_wrapper', '--adapter', 'forgel-e2e', '--', 'env', 'FORGEL_E2E_SCENARIOS=configuration_lifecycle', 'PYTHONPATH=src', 'python3', 'tests/e2e/run_client_terminal_e2e.py'] — rerun the configuration scenario to see the observed override and reset rows
- read_file: tests/e2e/gate_report.py — see how check details are printed so we can read full failure evidence
- edit_file: tests/e2e/run_client_terminal_e2e.py — observe the actual client rows for the environment override once
- edit_file: tests/e2e/run_client_terminal_e2e.py — observe the actual client rows after setting a stored value under the override
- edit_file: tests/e2e/run_client_terminal_e2e.py — observe the actual client rows after resetting the setting
- run: ['python3', '-m', 'forgel.test_wrapper', '--adapter', 'forgel-e2e', '--', 'env', 'FORGEL_E2E_SCENARIOS=configuration_lifecycle', 'PYTHONPATH=src', 'python3', 'tests/e2e/run_client_terminal_e2e.py'] — capture the client's actual override and reset screens
- context_page: obs-164 page 2 — read the middle of the run output with the debug screen observations
- search_files: ensure_daemon|daemon_ensure|--ensure @ src/forgel/cli.py — check how the daemon ensure command spawns the daemon and handles environment
- read_file: src/forgel/cli.py — read daemon ensure CLI handling
- search_files: def inspection_values|inspection_values\( @ tests/e2e/run_client_terminal_e2e.py — verify inspection_values used for harness daemon start strips the scenario call log
- search_files: def inspection_values @ tests/e2e/client_path.py — confirm inspection_values implementation
- edit_file: tests/e2e/run_client_terminal_e2e.py — inspect which daemon was started and whether the outside value reached its environment
- edit_file: tests/e2e/run_client_terminal_e2e.py — inspect which daemon serves the client's operation after the restart
- edit_file: tests/e2e/run_client_terminal_e2e.py — observe the daemon pids after the client's get
- run: ['python3', '-m', 'forgel.test_wrapper', '--adapter', 'forgel-e2e', '--', 'env', 'FORGEL_E2E_SCENARIOS=configuration_lifecycle', 'PYTHONPATH=src', 'python3', 'tests/e2e/run_client_terminal_e2e.py'] — see which daemon serves the overridden setting and whether it carries the outside value
- context_page: obs-172 page 2 — read debug lines for daemon start and env get
- search_files: os\.environ|environ\[|environ\.pop|clear @ src/forgel/daemon.py — check whether the daemon modifies its environment at startup
- run: ['python3', '-c', "import os,sys; sys.path.insert(0,'src'); from forgel import settings; os.environ['FORGEL_MODEL_RETRIES']='3'; print(settings.entry('models.retries', home='/tmp/none', environ=None))"] — confirm the alias resolves the outside value through the engine's settings module
- search_files: write_engine_wrapper @ tests/e2e/run_client_terminal_e2e.py — check whether the standard engine wrapper writer is imported
- read_file: tests/e2e/run_client_terminal_e2e.py — read the client_path imports
- edit_file: tests/e2e/run_client_terminal_e2e.py — name the file through which the scenario supplies the engine's runtime environment
- edit_file: tests/e2e/run_client_terminal_e2e.py — include the value row above a setting's closing notice in the observed window
- edit_file: tests/e2e/run_client_terminal_e2e.py — supply the engine's runtime environment from outside the client deterministically
- search_files: DEBUG|_start_daemon_and_wait|_stop_daemon_and_wait|configuration-engine|_configuration_values\( @ tests/e2e/run_client_terminal_e2e.py — locate the override steps to replace with the overlay-controlled restart
- read_file: tests/e2e/run_client_terminal_e2e.py — read scenario start to set the configuration engine wrapper
- read_file: tests/e2e/run_client_terminal_e2e.py — read override and reset region to replace daemon starts with overlay control
- edit_file: tests/e2e/run_client_terminal_e2e.py — launch the scenario's engine through the launcher that supplies its outside environment
- edit_file: tests/e2e/run_client_terminal_e2e.py — put the outside value into the engine's runtime environment through its launcher and observe the effective source
- edit_file: tests/e2e/run_client_terminal_e2e.py — check the effective outside value and stored value beneath it while the override is in force
- edit_file: tests/e2e/run_client_terminal_e2e.py — release the outside value from the engine's runtime environment and observe the stored value again
- edit_file: tests/e2e/run_client_terminal_e2e.py — remove the temporary reset debug observation
- edit_file: tests/e2e/run_client_terminal_e2e.py — leave no outside value, stored configuration or daemon behind
- edit_file: tests/e2e/run_client_terminal_e2e.py — let the client restart its daemon under the outside environment without racing the harness
- edit_file: tests/e2e/run_client_terminal_e2e.py — restart the engine daemon under the outside environment
- edit_file: tests/e2e/run_client_terminal_e2e.py — restart the engine daemon without the outside environment
- edit_file: tests/e2e/run_client_terminal_e2e.py — remove any stored configuration or supplied outside environment between scenarios
- edit_file: tests/e2e/run_client_terminal_e2e.py — keep the scenario's engine launcher bound to the run's engine home
- run: ['python3', '-m', 'forgel.test_wrapper', '--adapter', 'forgel-e2e', '--', 'env', 'FORGEL_E2E_SCENARIOS=configuration_lifecycle', 'PYTHONPATH=src', 'python3', 'tests/e2e/run_client_terminal_e2e.py'] — run the configuration scenario with the outside environment supplied through the engine launcher
- search_files: DEBUG @ tests/e2e/run_client_terminal_e2e.py — confirm no temporary debug output remains
- run: ['python3', '-m', 'forgel.test_wrapper', '--adapter', 'forgel-e2e', '--', 'env', 'FORGEL_E2E_SCENARIOS=broken_key_endpoint', 'PYTHONPATH=src', 'python3', 'tests/e2e/run_client_terminal_e2e.py'] — run the new broken key/endpoint real-terminal scenario
- read_file: tests/e2e/run_client_terminal_e2e.py — read broken scenario setup and message step to debug why no request arrived
- edit_file: tests/e2e/run_client_terminal_e2e.py — observe the stored pair, the engine environment and the failing call path
- run: ['python3', '-m', 'forgel.test_wrapper', '--adapter', 'forgel-e2e', '--', 'env', 'FORGEL_E2E_SCENARIOS=broken_key_endpoint', 'PYTHONPATH=src', 'python3', 'tests/e2e/run_client_terminal_e2e.py'] — observe why the broken-pair model request did not reach the local endpoint
- edit_file: tests/e2e/run_client_terminal_e2e.py — let the real failing model call run instead of being held by the provider pause
- edit_file: tests/e2e/run_client_terminal_e2e.py — remove the temporary debug observation of the broken-pair call
- run: ['python3', '-m', 'forgel.test_wrapper', '--adapter', 'forgel-e2e', '--', 'env', 'FORGEL_E2E_SCENARIOS=broken_key_endpoint', 'PYTHONPATH=src', 'python3', 'tests/e2e/run_client_terminal_e2e.py'] — verify the broken key/endpoint scenario against the real refusing endpoint
- edit_file: tests/e2e/run_client_terminal_e2e.py — observe the actual explanation the terminal drew for the broken pair
- run: ['python3', '-m', 'forgel.test_wrapper', '--adapter', 'forgel-e2e', '--', 'env', 'FORGEL_E2E_SCENARIOS=broken_key_endpoint', 'PYTHONPATH=src', 'python3', 'tests/e2e/run_client_terminal_e2e.py'] — see the terminal's actual broken key/endpoint explanation
- read_file: tests/e2e/run_client_terminal_e2e.py — check how _text normalises the screen for the explanation predicate
- search_files: ^def _text @ tests/e2e/run_client_terminal_e2e.py — read _text helper
- read_file: tests/e2e/run_client_terminal_e2e.py — read _text implementation
- edit_file: tests/e2e/run_client_terminal_e2e.py — read the explanation as wrapped prose across terminal rows
- run: ['python3', '-m', 'forgel.test_wrapper', '--adapter', 'forgel-e2e', '--', 'env', 'FORGEL_E2E_SCENARIOS=broken_key_endpoint', 'PYTHONPATH=src', 'python3', 'tests/e2e/run_client_terminal_e2e.py'] — verify the broken key/endpoint scenario now passes
- run: ['python3', '-m', 'forgel.test_wrapper', '--adapter', 'forgel-e2e', '--', 'env', 'FORGEL_E2E_SCENARIOS=broken_key_endpoint,configuration_lifecycle,free_text', 'PYTHONPATH=src', 'python3', 'tests/e2e/run_client_terminal_e2e.py'] — verify the new scenarios are order-independent and an existing terminal scenario runs against the configured engine
- run: ['python3', '-m', 'forgel.test_wrapper', '--adapter', 'forgel-e2e', '--', 'env', 'FORGEL_E2E_SCENARIOS=remote_daemon', 'PYTHONPATH=src', 'python3', 'tests/e2e/run_client_terminal_e2e.py'] — verify the remote-daemon scenario's engine counts as configured after the change
- run: ['python3', '-m', 'forgel.test_wrapper', '--adapter', 'forgel-e2e', '--', 'env', 'FORGEL_E2E_SCENARIOS=pickup_planning', 'PYTHONPATH=src', 'python3', 'tests/e2e/run_client_terminal_e2e.py'] — verify a pick-up scenario's own fresh engine counts as configured for its terminal session
- run: ['python3', '-m', 'forgel.test_wrapper', '--adapter', 'forgel-e2e', '--', 'env', 'FORGEL_E2E_SCENARIOS=pickup_requirements,pickup_coding,pickup_quality,pickup_review,pickup_audit,pickup_finalization', 'PYTHONPATH=src', 'python3', 'tests/e2e/run_client_terminal_e2e.py'] — verify the remaining pick-up scenarios keep their terminal sessions on a configured engine
- read_file: environment.yaml — read environment.yaml terminal gate description to bring it in line with the new scenarios
- edit_file: environment.yaml — describe the two new real-terminal scenarios and their selection in the environment contract
- write_file: tests/test_client_terminal_configuration.py — add unit checks for the new scenario declarations, the real refusing endpoint and the setting window reader
- run: ['python3', '-m', 'unittest', 'tests.test_client_terminal_configuration', 'tests.test_client_terminal_gate', 'tests.test_client_terminal_remote'] — run the new unit checks and the gate declaration tests
- search_files: DEBUG|configuration-outside-env|_start_daemon_and_wait @ tests/e2e/run_client_terminal_e2e.py — ensure no debug code or obsolete helper remains in the driver
- search_files: environment\(|RUN_MODEL_KEY|PICKUP_MODEL_KEY|REMOTE_MODEL_KEY|ISOLATED_DAEMON_SCENARIOS @ tests test_client_terminal*.py — check existing terminal unit tests for assumptions about the shared engine environment
- edit_file: tests/test_client_terminal_configuration.py — close the refused response cleanly in the unit test
- run: ['python3', '-m', 'unittest', 'discover', '-s', 'tests', '-p', 'test_client_terminal*.py'] — run every terminal gate unit test module affected by the declaration and scenario changes
- edit_file: tests/e2e/run_client_terminal_e2e.py — observe how the client answers a forwarded command on the unconfigured engine
- run: ['python3', '-m', 'forgel.test_wrapper', '--adapter', 'forgel-e2e', '--', 'env', 'FORGEL_E2E_SCENARIOS=configuration_lifecycle', 'PYTHONPATH=src', 'python3', 'tests/e2e/run_client_terminal_e2e.py'] — observe the client's answer to a forwarded command on the unconfigured engine
- context_page: obs-223 page 2 — read the client's answer to /tasks on the unconfigured engine
- edit_file: tests/e2e/run_client_terminal_e2e.py — prove a forwarded action is refused on the unconfigured engine while the session stays usable
- edit_file: tests/e2e/run_client_terminal_e2e.py — prove the session-ending action works in the same configured session
- run: ['python3', '-m', 'forgel.test_wrapper', '--adapter', 'forgel-e2e', '--', 'env', 'FORGEL_E2E_SCENARIOS=configuration_lifecycle', 'PYTHONPATH=src', 'python3', 'tests/e2e/run_client_terminal_e2e.py'] — verify the added forwarded-command refusal and session-ending checks pass
- edit_file: tests/e2e/run_client_terminal_e2e.py — prove the session-ending action works on the unconfigured engine
- run: ['python3', '-m', 'forgel.test_wrapper', '--adapter', 'forgel-e2e', '--', 'env', 'FORGEL_E2E_SCENARIOS=configuration_lifecycle', 'PYTHONPATH=src', 'python3', 'tests/e2e/run_client_terminal_e2e.py'] — verify the unconfigured session-ending check passes within the configuration scenario
- run: ['python3', '-m', 'unittest', 'tests.test_client_terminal_configuration', 'tests.test_client_terminal_gate', 'tests.test_client_terminal_remote'] — final run of the unit checks that cover the new declarations and helpers
- search_files: DEBUG|print\( @ tests/e2e/run_client_terminal_e2e.py — confirm no temporary debug printing remains in the terminal driver
