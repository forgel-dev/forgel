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
