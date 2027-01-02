# Task Spec: Send the engine's model request to the configured address and explain a broken key/endpoint pair in the real client session

## Document Information

| Field | Value |
|-------|-------|
| Feature | Send the engine's model request to the configured address and explain a broken key/endpoint pair in the real client session |
| Project | — |
| Task | `20270101180641_send-the-engine-s-model-request-to-the-c` |
| Plan | `20270101144603_engine-owned-runtime-settings-and-config` |
| Repository | `main` |
| Status | Specification |
| Version | 1.0.0 |
| Created | 2027-01-01T18:06:42+00:00 |
| Source | Plan `20270101144603_engine-owned-runtime-settings-and-config` |
| Author | Forgel requirements writer |

## Research

—

## Overview

In the declared real-terminal client end-to-end scenario, after the owner sets a model key and a model service address that really answers and refuses the presented credential and then sends an ordinary message, the engine sends no model request at all to that configured address, and the owner never sees the explanation that the model key and the model address do not work together. The scenario therefore proves nothing about the behaviour it claims, and the owner gets no usable diagnosis of a broken key and address pair. The defect lies in this engine repository: the value the owner configured from the client is not the value the session's engine actually calls, and the outcome can vary with the calendar if the pause schedule the engine applies around model work holds the ordinary message instead of calling the model.

**Outcome:** In the declared real-terminal client scenario the engine's model request really reaches the configured address, presents the configured key, receives the address's real credential refusal, and the owner sees in the client session a clear explanation in ordinary words that the model key and the model address pair does not work and that one of the two is specified incorrectly, naming the model key, the model address and the address that was asked, instead of a generic model failure or a deferred answer; the configured key appears on no terminal screen and in no recorded output; the session stays usable and a following action works; the scenario's outcome is the same on every run at any time and day and in any order with the other declared scenarios, from fully reset state; every other declared scenario and every other check of the repository remains intact.

## Product Intent

The engine owns the runtime configuration the owner sets from the client (D-173, D-175). A configured engine is one whose model key is present, with defaults or stored values for the model address and the model name, and a key and address pair that does not work must produce a clear explanation from a real failing model call instead of a generic failure (D-166). Verification of that behaviour is the real user experience in a real terminal on the full product stack (D-019, D-020, D-051, D-071), with every declared scenario deterministic and its state fully reset (D-122).

## User Experience

The owner, working in the real interactive client, sets a model key and a model address, sends an ordinary message, and is told plainly that the key and the address pair does not work and that one of the two is specified incorrectly, together with the model key setting, the model address setting and the address that was asked. The key itself never shows on the terminal or in any recorded output, the session does not crash or end, and the next action the owner takes in the same session works normally. Behind that, the address the owner configured really received the engine's model request with the owner's key and really answered it with the credential refusal.

## Roadmap

—

## Goals

- Make the engine really send its model request to the address the owner configured from the client, presenting the configured key, and surface the address's credential refusal as the clear key and address explanation in the client session.
- Make the declared real-terminal client scenario observe that real request, that refusal and that explanation, and go red when any of them is missing, when the key leaks or when the session stops working.
- Make that scenario's outcome deterministic — the same alone, in any order with the other declared scenarios, and at any time and on any day — from fully reset state.
- Keep every other declared scenario, every other check and the decided configuration behaviour intact.

## Non-Goals

- Changing the interactive client: it already forwards free text and shows the engine's answer.
- Changing the rule that an outside value in force overrides a stored value, which overrides a default, or removing the pause schedule the engine applies around model work.
- Introducing any duration or time budget or limit, or any retry limit or retry counter that interrupts the development loop.
- Reworking the settings catalogue, the configuration panel, the unconfigured state, or the other configuration scenarios beyond keeping them passing.
- Replacing any part of the engine's real model call with a stub, a fake, a recorded answer or any path that bypasses the engine's own request and diagnosis.
- Unrelated documentation rewrites.

## User Decisions

| ID | Decision | Source |
|----|----------|--------|
| — | D-166: Configured means a model key is present; defaults or stored values for the model address and the model name are sufficient and all other settings are optional; a key and address pair that does not work must produce a clear explanation. | Owner request, Decisions section and sections 2.6 and 2.7 |
| — | D-175: The engine owns one settings catalogue of every runtime setting it reads; only catalogue settings can be set; precedence stays outside value over stored value over default; an outside override is shown to the user; a restart-requiring setting says so; secrets live in the engine secret store and are never returned, echoed or written to a transcript or input history. | Owner request, sections 2.1-2.3 |
| — | D-176: An unconfigured engine shows a clear state naming the minimal data to set and the commands to use; on such an engine only the configuration, help and exit actions work, and the client stays usable after explaining that free text was not sent to the model. | Owner request, section 2.6 |
| — | D-173: The client is only the interface; it never reads or writes configuration files and never sets its own process environment for the engine, and every configuration read and write goes through the engine's runtime settings operations. | Owner request, section 2.5 and Product intent |
| — | D-174: The configuration work is one request covering the engine and the interactive client. | Owner request, opening paragraph |
| — | D-002 / D-119: The client is a thin interface; model access, the sandbox, checks, review and release approval stay in the engine. | User, 2026-11-16 18:31; earlier owner messages on separating the client |
| — | D-019 / D-020 / D-051 / D-071: Real-terminal end-to-end verification on the full product stack is mandatory; stub, fake or recorded evidence never stands in for the product's own interface. | Owner messages of 2026-12-02 and the recorded real-terminal verification decisions |
| — | D-122: Every end-to-end scenario must have a deterministic, reliably verifiable outcome, and state must be fully reset between scenarios or related groups so that execution order cannot affect the outcome. | Earlier recorded owner message introducing the binding end-to-end rules |
| — | D-123: Automated checks, guards or assertions that read documentation files are forbidden; documentation correctness is established by review of the text. | Earlier recorded owner messages on the rule prohibiting documentation checks |
| — | D-085: No hard limit or retry counter that interrupts the development loop may be introduced. | Owner message: «Никаких жёстких лимитов и счётчиков повторов, прерывающих цикл разработки, не вводить.» |
| — | No duration or time budget or limit may ever be introduced anywhere — in requirements, acceptance criteria, specifications, checks, gates or code — because duration protection is already provided by the runtime's liveness supervision; the recorded ban on retry limits and retry counters interrupting the development loop remains in force. | Owner replan request; recorded in the project's end-to-end verification rules |

## Functional Requirements

- **FR-1**: When the owner has set, from the client, a model key and a model service address that really answers and refuses the presented credential, sending an ordinary message makes the engine send a real model request to that configured address presenting that configured key, and the address answers that request with the credential refusal.
- **FR-2**: The owner then sees, in the client session, a clear explanation in ordinary words that the model key and the model address pair does not work and that one of the two is specified incorrectly, naming the model key, the model address and the address that was asked; a generic model failure, a deferred answer, a queued answer or a substitute answer does not appear in its place.
- **FR-3**: The configured key never appears on the terminal screen of that session and never in any observation the corresponding declared check records.
- **FR-4**: After the explanation the session stays usable: it has not ended or crashed, the prompt is present, and a following action taken in the same session is answered normally.
- **FR-5**: The declared real-terminal client scenario observes that the configured address really received a model request carrying the configured key and really answered it with the credential refusal, and reads the explanation on the terminal, failing when any of those is missing, when the explanation is generic, when the key is exposed, or when the session stops working afterwards.
- **FR-6**: The scenario gives the same outcome on every run, at any time of day and on any day of the week, alone and in any order with the other declared scenarios of the same gate, beginning from fully reset state, with no answer supplied by another part of the run or by the surrounding environment standing in for the configured address's answer.
- **FR-7**: The locally reachable stand-in used for the external model service answers only as that external service does; the engine's own request, credential presentation and diagnosis run unchanged, and no part of the engine's model call is replaced, bypassed or faked.
- **FR-8**: Every other declared end-to-end scenario and every other check of the repository stays intact, none removed, skipped or weakened; the existing checks that a real credential refusal is explained from a real model call remain and pass, and any engine behaviour changed for this task is covered by a check that fails on regression.
- **FR-9**: The written description of the declared scenario and of the broken key and address behaviour agrees with what is delivered; documentation is text, it is judged by reading it, and no automated check reads a documentation file.

## User Stories

- As the owner, I set a model key and a model address in the interactive client and send an ordinary message; when the pair does not work I see plainly that the key and the address do not work together and that one of the two is specified incorrectly, together with the address that was asked, so I know what to fix; my key never shows on the terminal and the session keeps working afterwards.
- As a maintainer, I want the declared real-terminal scenario to prove on every run and on any day that the engine really called the configured address, that the address refused the credential, and that the owner saw the explanation, so a regression cannot hide behind a substitute answer or the pause schedule.

## Acceptance Criteria

- **AC-1**: After the owner sets the broken key and address pair from the client and sends an ordinary message, the configured address receives a real model request carrying the configured key and answers it with the credential refusal. Check: the repository test gate running the declared real-terminal client scenario, which records what its address received.
- **AC-2**: The client's terminal shows the explanation that the model key and the model address pair does not work and that one of the two is specified incorrectly, naming the model key, the model address and the address that was asked, with no generic model failure and no deferred, queued or substitute answer in its place. Check: the same declared scenario run of the repository test gate.
- **AC-3**: The configured key appears on no terminal screen of the session and in no recorded output. Check: the same declared scenario run of the repository test gate, which inspects the terminal screens and the observations it records.
- **AC-4**: After the explanation the session is still alive at its prompt and a following action taken in the same session is answered normally. Check: the same declared scenario run of the repository test gate.
- **AC-5**: The declared scenario is red when no request reaches the configured address, when the request does not carry the configured key, or when the credential refusal does not reach the engine. Check: review of the scenario's own named checks, each able to fail independently, together with the scenario passing on the delivered behaviour.
- **AC-6**: The declared scenario is red when the explanation is missing, generic or does not name the pair and the address, when the key is exposed, or when the session no longer works afterwards. Check: review of the scenario's own named checks together with the scenario passing on the delivered behaviour.
- **AC-7**: The stand-in used for the external model service answers only as that external service does, and the engine's request, credential presentation and diagnosis run unaltered with no substituted path in the scenario. Check: review of the scenario's setup and of the engine path it exercises.
- **AC-8**: The scenario gives the same outcome alone, within the declared set and in another order of that set, and does not depend on the time of day, the day of the week, or on answers supplied by another part of the run. Check: review of the scenario's setup for calendar, clock or order dependence, and the scenario observed both alone and inside the declared set.
- **AC-9**: Every other declared scenario of the gate and every repository unit check still passes with nothing removed, skipped or weakened. Check: the repository test gate together with the gate's other declared scenarios.
- **AC-10**: The written description of the declared scenario and of the broken key and address behaviour matches what is delivered. Check: review.

## Work Packages

### 1. The engine really calls the configured address and explains the broken key and address pair in the client session
- When the owner has set, from the client, a model key and a model service address that really answers and refuses the presented credential, sending an ordinary message makes the engine send a real model request to that configured address presenting that configured key, and the address answers that request with the credential refusal.
- The owner then sees, in the client session, a clear explanation in ordinary words that the model key and the model address pair does not work and that one of the two is specified incorrectly, naming the model key, the model address and the address that was asked; a generic model failure, a deferred answer, a queued answer or a substitute answer does not appear in its place.
- The configured key never appears on the terminal screen of that session and never in any observation the corresponding declared check records.
- After the explanation the session stays usable: it has not ended or crashed, the prompt is present, and a following action taken in the same session is answered normally.
- After the owner sets the broken key and address pair from the client and sends an ordinary message, the configured address receives a real model request carrying the configured key and answers it with the credential refusal. Check: the repository test gate running the declared real-terminal client scenario, which records what its address received.
- The client's terminal shows the explanation that the model key and the model address pair does not work and that one of the two is specified incorrectly, naming the model key, the model address and the address that was asked, with no generic model failure and no deferred, queued or substitute answer in its place. Check: the same declared scenario run of the repository test gate.
- The configured key appears on no terminal screen of the session and in no recorded output. Check: the same declared scenario run of the repository test gate, which inspects the terminal screens and the observations it records.
- After the explanation the session is still alive at its prompt and a following action taken in the same session is answered normally. Check: the same declared scenario run of the repository test gate.

### 2. The declared real-terminal scenario proves the real request, the credential refusal and the explanation, and goes red when they are missing
- The declared real-terminal client scenario observes that the configured address really received a model request carrying the configured key and really answered it with the credential refusal, and reads the explanation on the terminal, failing when any of those is missing, when the explanation is generic, when the key is exposed, or when the session stops working afterwards.
- The declared scenario is red when no request reaches the configured address, when the request does not carry the configured key, or when the credential refusal does not reach the engine. Check: review of the scenario's own named checks, each able to fail independently, together with the scenario passing on the delivered behaviour.
- The declared scenario is red when the explanation is missing, generic or does not name the pair and the address, when the key is exposed, or when the session no longer works afterwards. Check: review of the scenario's own named checks together with the scenario passing on the delivered behaviour.

### 3. The scenario's outcome is deterministic and the external model service is not substituted
- The scenario gives the same outcome on every run, at any time of day and on any day of the week, alone and in any order with the other declared scenarios of the same gate, beginning from fully reset state, with no answer supplied by another part of the run or by the surrounding environment standing in for the configured address's answer.
- The locally reachable stand-in used for the external model service answers only as that external service does; the engine's own request, credential presentation and diagnosis run unchanged, and no part of the engine's model call is replaced, bypassed or faked.
- The stand-in used for the external model service answers only as that external service does, and the engine's request, credential presentation and diagnosis run unaltered with no substituted path in the scenario. Check: review of the scenario's setup and of the engine path it exercises.
- The scenario gives the same outcome alone, within the declared set and in another order of that set, and does not depend on the time of day, the day of the week, or on answers supplied by another part of the run. Check: review of the scenario's setup for calendar, clock or order dependence, and the scenario observed both alone and inside the declared set.

### 4. Every other check stays intact and the written description agrees with the delivered behaviour
- Every other declared end-to-end scenario and every other check of the repository stays intact, none removed, skipped or weakened; the existing checks that a real credential refusal is explained from a real model call remain and pass, and any engine behaviour changed for this task is covered by a check that fails on regression.
- The written description of the declared scenario and of the broken key and address behaviour agrees with what is delivered; documentation is text, it is judged by reading it, and no automated check reads a documentation file.
- Every other declared scenario of the gate and every repository unit check still passes with nothing removed, skipped or weakened. Check: the repository test gate together with the gate's other declared scenarios.
- The written description of the declared scenario and of the broken key and address behaviour matches what is delivered. Check: review.

## End-to-end Scope

—

## Scope Boundaries

- The engine's model-call path taken by an ordinary owner message sent from the interactive client when a model key and a model service address have been configured from that client.
- The explanation the owner sees in the client session when the configured address refuses the configured key.
- The declared real-terminal client scenario that proves this behaviour, its determinism, its state reset, and its independence from answers supplied by another part of the run.
- Keeping every other declared end-to-end scenario and every other check of the repository intact.
- Changing the interactive client: it already forwards free text and shows the engine's answer.
- Changing the rule that an outside value in force overrides a stored value, which overrides a default, or removing the pause schedule the engine applies around model work.
- Introducing any duration or time budget or limit, or any retry limit or retry counter that interrupts the development loop.
- Reworking the settings catalogue, the configuration panel, the unconfigured state, or the other configuration scenarios beyond keeping them passing.
- Replacing any part of the engine's real model call with a stub, a fake, a recorded answer or any path that bypasses the engine's own request and diagnosis.
- Unrelated documentation rewrites.

## Risks

- The declared scenario can pass on some days of the week and fail on others if the pause schedule the engine applies around model work stays in force for the session, which would keep the defect hidden on some runs; the outcome must become independent of the calendar and of the surrounding pause settings.
- Correcting the session's engine state must not remove the pause schedule feature or change the decided precedence of an outside value over a stored value over a default.
- Giving this scenario its own engine life-cycle arrangement conflicts with an existing repository check that currently records this scenario as not managing its own engine process; that check must follow the corrected arrangement without weakening the property it guards.
- Making the scenario's setup or cleanup broader than the scenario could destabilise the other declared scenarios of the same gate.
- The written description of the scenario already claims the required behaviour; if it is not aligned with what the corrected scenario does, documentation diverges from the delivered product.
- Substituting any part of the engine's model call, credential presentation or diagnosis to obtain a green scenario would invalidate the evidence and be rejected by review and audit.

## Open Questions

- None.

## Assumptions

- The engine already has a real model request path and an explanation of a broken key and address pair, and those are unit-checked; the defect is that in the declared scenario no request reaches the configured address and no explanation reaches the session.
- In the current declared scenario the session's engine does not run with the key and address the owner set, because the surrounding run supplies its own model answers and its own pause settings, and the pause schedule the engine applies around model work can hold an ordinary owner message as deferred work instead of calling the model on some days of the week.
- The interactive client already forwards ordinary text to the engine and shows the engine's answer, including an explanation, so no client change is needed for the required behaviour.
- The declared scenario, its locally reachable stand-in for the external model service, and the state the session's engine runs with can all be corrected inside this repository without touching the other declared scenarios.
- The declared scenario can be made independent of answers supplied by another part of the run and of the surrounding pause settings while still letting the engine's real request, credential presentation and diagnosis run unaltered.

## Related Documents

- FORGEL.md
- AGENTS.md
- tests/e2e/README.md
- environment.yaml

## Revision History

- 1.0.0 — initial specification: the engine really calls the configured model address and explains a broken key and address pair in the declared real-terminal client scenario, verified deterministically with nothing removed or weakened.
- 1.1.0 — requirements and acceptance grouped into four cohesive work packages with integer indices and at most four acceptance criteria each; implementation details, paths, identifiers and commands removed from the requirement-side fields.
- 1.2.0 — every work package carries a title; work package indices remain JSON integers and each index appears exactly once.
