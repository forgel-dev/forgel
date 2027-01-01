# Task Spec: Prove configuration from the client and the broken key/endpoint explanation in declared real-terminal scenarios

## Document Information

| Field | Value |
|-------|-------|
| Feature | Prove configuration from the client and the broken key/endpoint explanation in declared real-terminal scenarios |
| Project | — |
| Task | `20270101171700_prove-configuration-from-the-client-and-` |
| Plan | `20270101144603_engine-owned-runtime-settings-and-config` |
| Repository | `main` |
| Status | Specification |
| Version | 1.0.0 |
| Created | 2027-01-01T17:17:01+00:00 |
| Source | Plan `20270101144603_engine-owned-runtime-settings-and-config` |
| Author | Forgel requirements writer |

## Research

—

## Overview

The release's declared real-terminal proof of configuring the engine from Forgel Code and of the broken model key/endpoint explanation had to be reopened because it was judged against a duration budget and because the behaviour it assumed has been corrected by the rest of the release: the client did not report the engine configured after the key was accepted, the message never reached the engine so the configured address got no request, and the client presented a missing key the engine never reported. The release needs that proof reworked so the configuration story is actually proven on the full stack, deterministically, from freshly reset state, with no duration or time budget anywhere and without removing or weakening any scenario.

**Outcome:** The declared real-terminal scenarios prove, on the installed client in a real terminal against a really running engine, the whole configuration story: the unconfigured state in which only configuration, help and exit work and free text is explained as not sent to the model; the transition to a configured engine after the model key is entered without echo, with the client reporting the engine configured and agreeing with the engine's own configuration report; an ordinary message reaching the model and its answer appearing; a setting's stored, environment and default origins and its reset; and the clear explanation of a broken key and endpoint pair, naming the pair and the address, produced from a real failing model call whose request really arrived at the configured address and was refused. Each scenario starts from freshly reset state of its own, gives the same outcome alone or in any order, fails naming the broken property on regression, no check is decided by elapsed time, no duration or time budget applies to the run or the reset, and no scenario or check is removed or weakened.

## Product Intent

A newcomer must be able to open Forgel Code, understand the engine's configuration state immediately, configure the engine from the client and get a clear explanation instead of a generic model failure when the model key and endpoint pair does not work; the engine owns configuration and the client is only its interface. The real-terminal proof must show that this works for a real user, and it must prove behaviour rather than speed.

## User Experience

In a real terminal the owner opens the client against a fresh engine and sees at once that the engine is not configured, the model key to set and the three actions that work; free text is explained as not sent to the model and the session stays usable; the model key is typed without a single character being drawn and the client then reports the engine configured; the next ordinary message reaches the model and its answer appears; a setting shows its stored source, an outside value taking precedence, the stored value again once that value is gone, and the default after a reset; with a bad key and endpoint pair the terminal explains plainly that the key and address pair does not work and that one of the two is specified incorrectly, naming the pair and the address, and the session still works afterwards.

## Roadmap

—

## Goals

- The declared real-terminal configuration proof reflects the corrected engine and client behaviour and passes on the full stack.
- The broken key/endpoint explanation is proven from a real failing model call whose request really reaches the configured address and is refused.
- Every configuration property is proven deterministically from freshly reset state, alone and in any order with the other scenario.
- No declared scenario is removed or weakened, and no check or criterion depends on elapsed time or on a duration budget.
- The gate documentation describing these scenarios matches delivered behaviour.

## Non-Goals

- Client behaviour fixes in the client repository; those are delivered by the release's client tasks and this task only proves them on the full stack.
- Reworking the already delivered configuration-surfaces proof (the settings panel and the non-interactive configuration surface); its result stands as done and is not reopened or weakened.
- Removing the existing duration-budget check and its wording from the gate documentation; that is delivered by a separate task of this plan, and this task neither performs nor relies on that removal.
- Cleanup of running work and temporary state left behind by earlier aborted runs; that is a separate task of this plan.
- Changing how owner messages are taken up while an agent works; that is a separate task of this plan.
- Any change to task acceptance, deploy or any other command surface.
- Any duration or time budget, limit or threshold for the end-to-end run or for the state reset.

## User Decisions

| ID | Decision | Source |
|----|----------|--------|
| — | Configured means a model key is present; defaults or stored values for the model endpoint and model name are sufficient and all other settings are optional; a failing key/endpoint pair must produce a clear explanation that one of the two is specified incorrectly. | D-166 — Owner request, Decisions section and sections 2.6 and 2.7 |
| — | An unconfigured engine shows a clear state naming the minimal data to set and the commands to use; only the configuration, help and exit actions work; any other free text receives a clear explanation that it was not sent to the model; the client does not crash and stays usable afterwards. | D-176 — Owner request, section 2.6 |
| — | The engine owns the settings catalog with validation, defaults, scopes, descriptions, secrecy and environment aliases; precedence stays environment over stored over default with the override visible; a restart-requiring setting says so; secrets live in the engine's secret store and are never returned, echoed or written to the transcript or input history. | D-175 — Owner request, sections 2.1-2.3 |
| — | The client is only the interface: it never reads or writes configuration files and never sets its own process environment for the engine; every configuration read and write goes through the engine's runtime settings operations. | D-173 — Owner request, section 2.5 and Product intent |
| — | Every declared end-to-end scenario has a deterministic, reliably verifiable outcome, and state is fully reset between scenarios or groups so that order cannot affect any outcome, with a reset cost proportionate to the goal. | D-122 / D-142 — Owner message introducing the binding end-to-end rules |
| — | Real-terminal end-to-end verification is mandatory and must fail on regression; verification on stubs, fake screens, recorded transcripts or simulated input is never evidence. | D-019, D-020, D-051, D-071 — Owner messages on real-terminal end-to-end verification |
| — | Automated tests that read documentation files are forbidden; documentation correctness is established by review of the text. | D-123 / D-143 — Owner messages on the rule prohibiting documentation tests |
| — | No hard limits or retry counters that interrupt the development loop may be introduced. | D-085 / D-087 — Owner message on native tools and limits |
| — | Drop the budget-driven rework of the configuration-surfaces proof: its delivered result stands as done, it is not reopened or reworked for duration, and none of its delivered behaviour is removed or weakened. | Owner replan request, item 1 (this request) |
| — | No duration or time budget or limit may ever be introduced anywhere — in requirements, acceptance criteria, specifications, tests, gates or code; duration protection is already covered by the watchdog and any new duration limit is redundant and harmful. | Owner replan request, item 3 — binding instruction; its product-decision entry is delivered by another task of this plan, so it is cited from the owner's request here |

## Functional Requirements

- **FR-1**: In a real terminal session of the installed client against a fresh engine that holds no model key, the opening screen states that the engine is not configured, names the data the engine itself reports as missing, and names configuration, help and exit as the actions that work; the state shown agrees with the engine's own configuration report.
- **FR-2**: On that unconfigured engine the help action lists every action the session offers together with what each one does, and one action named in that listing is exercised successfully in the same session.
- **FR-3**: On that unconfigured engine any free text that is not a session-ending word receives a clear explanation that it was not sent to the model with no model request made and the session stays usable for the next action; an action forwarded to the engine other than configuration, help and exit is refused as unavailable and sends nothing to the engine; the session-ending action ends the session.
- **FR-4**: Entering the model key through the client's settings asks for the value without drawing any character of it, stores it in the engine's own secret store, and is followed by the client reporting the engine configured with the unconfigured notice gone; at every step the configured state the client shows agrees with the engine's own configuration report, so a missing value the engine does not report is never presented to the owner.
- **FR-5**: An engine counts as configured with only the model key present, defaults or stored values for the model service address and the model name being sufficient; once configured, an ordinary message typed in the session reaches the model and its answer appears on the terminal.
- **FR-6**: Neither the model key nor any other secret the scenarios use appears on any terminal screen, in any answer, in the stored conversation transcript or in the input history, and the client keeps no stored configuration copy of it.
- **FR-7**: In the same session a value set from the client is stored in the engine and shown with its stored source; an outside value present in the engine's own runtime environment is shown as the effective value with the environment source and takes precedence over the stored value; the stored value and its stored source show again once that outside value is gone; and a reset from the client returns the default value and default source while the engine's own state holds no old stored value.
- **FR-8**: The declared real-terminal scenario for a broken model key and endpoint pair configures a model key and a model service address from the client, that address being a locally reachable stand-in for the genuinely external model service which really answers the engine's model request and refuses the presented credential.
- **FR-9**: An ordinary message typed in that session makes the engine's real model call reach the configured address; the recorded incoming requests show the request really arrived and was refused; the terminal shows the clear explanation that the key and address pair does not work and that one of the two is specified incorrectly, naming the key, the address setting and the configured address value and not a generic model failure; and a following action in the same session still works.
- **FR-10**: Each of the two scenarios starts from freshly reset state of its own, runs the installed client in a real terminal against a really running engine, leaves nothing it started still running or serving afterwards, gives the same outcome alone or in any order with the other, and when a behaviour regresses fails naming the broken property with the screen or state it observed instead of skipping or passing.
- **FR-11**: No check in these scenarios passes or fails because of elapsed time, and no duration or time budget or limit applies to the end-to-end run or to the reset between scenarios.
- **FR-12**: No declared scenario is removed and no check inside them is weakened or deleted; any check whose expectation changes because of the release's corrected behaviours is brought into line without losing its other properties.
- **FR-13**: The gate documentation describing these scenarios states their delivered behaviour and states no duration budget for the run or the reset, and its correctness is established by reading the text, never by an automated check that reads documentation.

## User Stories

- As the owner, I want a fresh engine to tell me at once in Forgel Code that it is not configured and which actions work, so that I can get started without reading source or documentation.
- As the owner, I want to enter my model key in the client without a single character being drawn, so that my credential stays in the engine's secret store and never in my transcript or history.
- As the owner, I want the client to report the engine configured as soon as the key is accepted and my next message to reach the model, so that I know configuration actually took effect.
- As the owner, I want to see where a setting's effective value comes from and get its default back on reset, so that I understand what my engine is running with.
- As the owner, I want a broken key and endpoint pair to be explained plainly, naming the pair and the address, so that I know one of them is wrong instead of seeing a generic failure.
- As the release owner, I want the real-terminal configuration proof to be deterministic and free of any duration budget, so that a green run means the behaviour works rather than that the run was fast enough.

## Acceptance Criteria

- **AC-1**: In the declared real-terminal run, a session of the installed client against a freshly reset engine with no model key shows the not-configured state naming the missing data and the configuration, help and exit actions; free text is explained as not sent to the model with no model request; another forwarded action is refused as unavailable; the session answers the next action; the session-ending action ends the session.
- **AC-2**: In the same run, the help listing describes each offered action, and one listed action is exercised successfully in the same session.
- **AC-3**: After the key is accepted, the engine's own state holds the stored key and the client reports the engine configured with the unconfigured notice gone, agreeing with the engine's own configuration report.
- **AC-4**: No character of the entered key is drawn while it is typed, and that secret appears on no observed screen, in no answer, in the stored conversation and in the input history, with no client-side copy of it.
- **AC-5**: Once configured, an ordinary message typed in the session reaches the model and its answer appears on the terminal.
- **AC-6**: The session shows the stored source for a value set from the client, the environment source and its precedence for an outside value in force, the stored value and stored source again once that outside value is gone, and the default value and default source after a reset, with the engine's own state holding no old stored value.
- **AC-7**: From the client the model key and the answering, credential-refusing model service address are configured and the engine counts as configured.
- **AC-8**: An ordinary message produces a real model request that arrives at the configured address and is refused, and the terminal shows the explanation naming the key, the address setting and the configured address value, with no generic model failure.
- **AC-9**: A following action in the same session still works after the explanation.
- **AC-10**: Each of the two scenarios is declared and selectable on its own, runs green alone and in both orders with the other from freshly reset state, and leaves nothing it started running or serving afterwards.
- **AC-11**: No check in the two scenarios is decided by elapsed time, and no duration budget or limit applies to the run or to the state reset.
- **AC-12**: The declared scenario set is not reduced and no check in the affected scenarios is weakened or deleted, every changed check being justified by the corrected behaviour it now proves.
- **AC-13**: The gate documentation describes these scenarios as delivered and states no duration budget for the run or the reset, established by reading the text.

## Work Packages

### 1. The unconfigured engine on a real terminal
- In a real terminal session of the installed client against a fresh engine that holds no model key, the opening screen states that the engine is not configured, names the data the engine itself reports as missing, and names configuration, help and exit as the actions that work; the state shown agrees with the engine's own configuration report.
- On that unconfigured engine the help action lists every action the session offers together with what each one does, and one action named in that listing is exercised successfully in the same session.
- On that unconfigured engine any free text that is not a session-ending word receives a clear explanation that it was not sent to the model with no model request made and the session stays usable for the next action; an action forwarded to the engine other than configuration, help and exit is refused as unavailable and sends nothing to the engine; the session-ending action ends the session.
- In the declared real-terminal run, a session of the installed client against a freshly reset engine with no model key shows the not-configured state naming the missing data and the configuration, help and exit actions; free text is explained as not sent to the model with no model request; another forwarded action is refused as unavailable; the session answers the next action; the session-ending action ends the session.
- In the same run, the help listing describes each offered action, and one listed action is exercised successfully in the same session.

### 2. From unconfigured to configured
- Entering the model key through the client's settings asks for the value without drawing any character of it, stores it in the engine's own secret store, and is followed by the client reporting the engine configured with the unconfigured notice gone; at every step the configured state the client shows agrees with the engine's own configuration report, so a missing value the engine does not report is never presented to the owner.
- An engine counts as configured with only the model key present, defaults or stored values for the model service address and the model name being sufficient; once configured, an ordinary message typed in the session reaches the model and its answer appears on the terminal.
- Neither the model key nor any other secret the scenarios use appears on any terminal screen, in any answer, in the stored conversation transcript or in the input history, and the client keeps no stored configuration copy of it.
- After the key is accepted, the engine's own state holds the stored key and the client reports the engine configured with the unconfigured notice gone, agreeing with the engine's own configuration report.
- No character of the entered key is drawn while it is typed, and that secret appears on no observed screen, in no answer, in the stored conversation and in the input history, with no client-side copy of it.
- Once configured, an ordinary message typed in the session reaches the model and its answer appears on the terminal.

### 3. Where a setting's value comes from
- In the same session a value set from the client is stored in the engine and shown with its stored source; an outside value present in the engine's own runtime environment is shown as the effective value with the environment source and takes precedence over the stored value; the stored value and its stored source show again once that outside value is gone; and a reset from the client returns the default value and default source while the engine's own state holds no old stored value.
- The session shows the stored source for a value set from the client, the environment source and its precedence for an outside value in force, the stored value and stored source again once that outside value is gone, and the default value and default source after a reset, with the engine's own state holding no old stored value.

### 4. The broken key and endpoint pair from a real failing call
- The declared real-terminal scenario for a broken model key and endpoint pair configures a model key and a model service address from the client, that address being a locally reachable stand-in for the genuinely external model service which really answers the engine's model request and refuses the presented credential.
- An ordinary message typed in that session makes the engine's real model call reach the configured address; the recorded incoming requests show the request really arrived and was refused; the terminal shows the clear explanation that the key and address pair does not work and that one of the two is specified incorrectly, naming the key, the address setting and the configured address value and not a generic model failure; and a following action in the same session still works.
- From the client the model key and the answering, credential-refusing model service address are configured and the engine counts as configured.
- An ordinary message produces a real model request that arrives at the configured address and is refused, and the terminal shows the explanation naming the key, the address setting and the configured address value, with no generic model failure.
- A following action in the same session still works after the explanation.

### 5. Determinism, no duration budget, nothing weakened, documentation
- Each of the two scenarios starts from freshly reset state of its own, runs the installed client in a real terminal against a really running engine, leaves nothing it started still running or serving afterwards, gives the same outcome alone or in any order with the other, and when a behaviour regresses fails naming the broken property with the screen or state it observed instead of skipping or passing.
- No check in these scenarios passes or fails because of elapsed time, and no duration or time budget or limit applies to the end-to-end run or to the reset between scenarios.
- No declared scenario is removed and no check inside them is weakened or deleted; any check whose expectation changes because of the release's corrected behaviours is brought into line without losing its other properties.
- The gate documentation describing these scenarios states their delivered behaviour and states no duration budget for the run or the reset, and its correctness is established by reading the text, never by an automated check that reads documentation.
- Each of the two scenarios is declared and selectable on its own, runs green alone and in both orders with the other from freshly reset state, and leaves nothing it started running or serving afterwards.
- No check in the two scenarios is decided by elapsed time, and no duration budget or limit applies to the run or to the state reset.
- The declared scenario set is not reduced and no check in the affected scenarios is weakened or deleted, every changed check being justified by the corrected behaviour it now proves.
- The gate documentation describes these scenarios as delivered and states no duration budget for the run or the reset, established by reading the text.

## End-to-end Scope

—

## Scope Boundaries

- Reworking the declared real-terminal scenarios that prove configuration from the client and the broken model key/endpoint explanation, so they prove the corrected engine and client behaviour on the full stack.
- Keeping the properties those scenarios already prove: the unconfigured state and the three actions that work on it, the help listing, the free-text explanation with the session still usable, key entry without echo, the configured transition, a message reaching the model, the secret never visible, setting origins and reset, the broken pair explanation from a real failing model call with the request really arriving and being refused, and the session usable afterwards.
- Engine-side corrections in this repository where the reworked proof exposes an engine defect in the configuration report, in what makes an engine count as configured, in the real model call path or in the broken-pair explanation.
- Bringing the gate documentation that describes these scenarios into line with delivered behaviour, verified by reading the text only.
- Client behaviour fixes in the client repository; those are delivered by the release's client tasks and this task only proves them on the full stack.
- Reworking the already delivered configuration-surfaces proof (the settings panel and the non-interactive configuration surface); its result stands as done and is not reopened or weakened.
- Removing the existing duration-budget check and its wording from the gate documentation; that is delivered by a separate task of this plan, and this task neither performs nor relies on that removal.
- Cleanup of running work and temporary state left behind by earlier aborted runs; that is a separate task of this plan.
- Changing how owner messages are taken up while an agent works; that is a separate task of this plan.
- Any change to task acceptance, deploy or any other command surface.
- Any duration or time budget, limit or threshold for the end-to-end run or for the state reset.

## Risks

- The configuration scenarios share their checks with other scenarios of the same gate; a rework can accidentally weaken checks other scenarios depend on.
- A proof run against the stand-in model service can pass while the real failing path differs; the checks must stay tied to the engine's own reported wording and to the recorded incoming request and refusal.
- Tying a check to an exact client phrase instead of the engine's own reported wording makes the proof fragile against wording changes and can hide a genuine defect.
- A check that waits on elapsed time, or a reintroduced duration threshold, would violate the owner's prohibition and make a green run mean speed instead of behaviour; existing bounded waits are the only allowed time element.
- Leftover running work, displays, terminals or temporary state from earlier aborted end-to-end runs (addressed by the separate cleanup task of this plan) can make this scenario see state left by another run; until that task lands a scenario can be non-deterministic for a reason outside its own change.
- The client fixes live in the client repository; if they do not land as delivered, this scenario fails naming the client property the release promised to fix, which blocks the release.
- The gate documentation also describes other scenarios; an edit can restate a duration budget another task removes, or add volatile implementation detail the documentation rules forbid.

## Open Questions

- None.

## Assumptions

- The proof stays in the already declared real-terminal scenarios for the configuration lifecycle and the broken key/endpoint pair; the settings-panel and non-interactive configuration scenarios belong to the completed task and are kept passing rather than reworked.
- Where the reworked proof exposes an engine defect — for example in the engine's configuration report, in the semantics of which settings make an engine configured, in the real model call path or in the broken-pair explanation — the engine is corrected in this repository as part of this task.
- The client-side defects that blocked the proof (the client not reporting the engine as configured after the key is accepted, the message never reaching the engine so the configured address got no request, the client presenting a missing key the engine never reported) are corrected by the release's client tasks; this task proves them on the full stack and therefore runs after those fixes.
- The model service is genuinely external to the product and may be substituted by a locally reachable stand-in that really answers the engine's model request and refuses the presented credential, so the engine's own request path and diagnosis run unchanged; the other model answers of the shared run still come from outside the stack.
- Waits for an awaited screen, terminal action, engine state or running work remain bounded and fail naming the missing behaviour when the awaited outcome does not appear; such a bounded wait is not a duration budget.
- The client's configured state is judged against the engine's own configuration report because the engine owns configuration and the client is only the interface, so the proof cannot be satisfied by client-side text alone.
- The owner's prohibition on any duration or time budget (replan request, item 3) applies to this task; its product-decision entry is delivered by another task of this plan, so it is cited from the owner's request here.

## Related Documents

- docs/program/decisions.md
- docs/program/state.md
- tests/e2e/README.md
- environment.yaml

## Revision History

- 1.0.0 — Initial specification for the reworked real-terminal proof of configuring the engine from the client and of the broken model key/endpoint explanation, in repository main.
- 1.1.0 — Rewritten after validation: requirements and acceptance grouped into five work packages with at most four acceptance criteria each, every index appearing once, and implementation detail removed from requirements, acceptance, constraints, goals, user stories, risks and assumptions; documentation remains review-only.
- 1.2.0 — Work packages given explicit titles so each package is identified by its name.
