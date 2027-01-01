# Task Spec: Explain a broken model key and endpoint pair from a real client session

## Document Information

| Field | Value |
|-------|-------|
| Feature | Explain a broken model key and endpoint pair from a real client session |
| Project | — |
| Task | `20270101171659_explain-a-broken-model-key-and-endpoint-` |
| Plan | `20270101144603_engine-owned-runtime-settings-and-config` |
| Repository | `code` |
| Status | Specification |
| Version | 1.0.0 |
| Created | 2027-01-01T17:17:01+00:00 |
| Source | Plan `20270101144603_engine-owned-runtime-settings-and-config` |
| Author | Forgel requirements writer |

## Research

—

## Overview

In a real client session against a real engine, after the owner stores a model key and a model address through Forgel Code, the session does not present the engine as configured the way the engine reports itself: the client treats the engine as unconfigured, refuses the owner's free text on its own, the configured model address never receives the engine's model request, and the owner never sees the engine's explanation that the model key and endpoint pair does not work. The session's view of the configuration state must mirror the engine's own report, the model key and model address must be stored by the engine, free text must reach the engine whenever the engine reports configured, and the engine's broken-pair explanation must appear in the session with the session staying usable afterwards.

**Outcome:** In a Forgel Code session against a real engine: after the model address and the model key are stored through the client, the session presents the engine exactly as the engine reports itself, with no guess of its own and no setting forced as missing that the engine did not report; an ordinary owner message is handed to the engine as a model request and the configured model address really receives the engine's model call; the terminal shows the engine's explanation that the model key and endpoint pair does not work and that one of the two is specified incorrectly, naming the model key setting, the model address setting and the address in use, instead of a generic model failure and instead of the unconfigured state; after that explanation the session is still usable and the secret key value appears nowhere; the declared real-terminal verification of this behaviour and of the configuration lifecycle passes, and all repository checks stay satisfied with nothing removed or weakened.

## Product Intent

A newcomer must be able to open Forgel Code, understand the engine's configuration state immediately, configure the engine from the client, and get a clear explanation when the model key and endpoint pair does not work instead of a generic model failure. Everything configured is owned and validated by the engine at runtime; the client is only the interface and keeps no configuration of its own (owner request sections 2.2, 2.5 and 2.7 and product intent; decisions D-166 and D-173).

## User Experience

The owner opens Forgel Code in a terminal against an engine with no model key and sees the clear unconfigured state. Through the configuration surface the owner stores a model service address and then, with no echo, a model key; the engine accepts and stores both and answers, and the unconfigured state ends in the same session without a restart. The owner types an ordinary message; it really goes to the engine and the engine's model call really reaches the configured address. Because the key and address pair does not work, the address refuses the credential and the terminal shows the engine's explanation that the key and endpoint pair does not work and that one of the two is specified incorrectly, naming both settings and the address in use — not a generic model failure and not the unconfigured state. The input is available again, the next action works, and no character of the key value ever appeared on the screen, in the kept conversation or in the input history.

## Roadmap

—

## Goals

- The session's view of the configuration state is always the engine's own most recent report, never a guess of the client's and never a setting forced as missing that the engine did not report.
- After the owner stores the model key and the model address through the session, the session reports the engine configured exactly as the engine reports it and ends the unconfigured state in the same session.
- With the engine reporting itself configured, the owner's ordinary message reaches the engine as a model request and the configured model address really receives the engine's model call.
- A broken model key and endpoint pair produces the engine's clear explanation in the session, naming the model key setting, the model address setting and the address in use, instead of a generic model failure and instead of the unconfigured state.
- The session stays usable after the explanation and the secret model key value never appears on the screen, in the kept conversation or in the input history.
- The declared real-terminal verification for this behaviour and the configuration lifecycle passes against the client built from this repository and the real engine, with every repository check green and nothing removed or weakened.

## Non-Goals

- Changing the engine's model call, its detection of a broken key and endpoint pair, or its explanation wording; that belongs to the engine repository and its own real-terminal proof task.
- Changing the unconfigured-engine rules themselves — only configuration, help and exit work, free text is explained as not sent, the session stays usable — which stay exactly as delivered.
- Adding a connection or configuration surface for the settings that decide which engine the client talks to, a web interface, a new model provider or a new messaging channel.
- Changing the client's display-side masking behaviour or fixing occasional false masking of ordinary words; only the explanation's setting names and address in use must remain visible.
- Introducing any duration or time budget or limit anywhere, or requiring a run or a state reset to fit one.
- Removing, skipping or weakening any existing check or declared end-to-end scenario, including those about the unconfigured state, configuration, secret masking and message delivery.
- A documentation rewrite; only consistency of existing client documentation with the delivered behaviour is judged, and by review of the text.

## User Decisions

| ID | Decision | Source |
|----|----------|--------|
| — | Configured means a model key is present; defaults or stored values for the model endpoint and model name are sufficient and all other settings are optional; a failing key/endpoint pair must produce a clear explanation naming the broken pair instead of a generic failure. | D-166, owner request sections 2.6 and 2.7 |
| — | The client is only the interface: it keeps no configuration of its own and every configuration read and write goes through the engine's runtime settings through the client library. | D-173, owner request section 2.5 and product intent |
| — | The engine owns the settings catalogue, the precedence over environment, stored value and default, and the secret store; secrets are never returned, echoed or written to the transcript or the input history, and setting a secret asks for its value without echo. | D-175, owner request sections 2.1-2.3 |
| — | An unconfigured engine shows a clear state; only configuration, help and exit work; any other free text is explained as not sent to the model; the client does not crash and stays usable afterwards. | D-176, owner request section 2.6 |
| — | A message sent in Forgel Code must stay continuously visible while the engine accepts it or starts work on it. | D-156, owner message item 1 of the 2026-12-10 request |
| — | Real-terminal end-to-end verification is mandatory and does not accept stub or simulated input as evidence. | D-019, D-020, D-051, D-071 |
| — | Every end-to-end scenario must have a deterministic, reliably verifiable outcome and state must be fully reset between scenarios or related groups with a reset cost proportionate to the goal. | D-122 / D-142 |
| — | Automated tests that read documentation files are forbidden; documentation correctness is established by review of the text. | D-123 / D-143 |
| — | The client's display-side masking stays as it is; occasional false masking of ordinary words is acceptable and is not part of this work. | D-170, owner request section 3.3 and decisions |
| — | No duration or time budget or limit may ever be introduced anywhere — in requirements, acceptance criteria, specifications, tests, gates or code; all duration protection is covered by the watchdog. | Owner's release-replan request, item 3 (2026-12-31); not yet recorded as a product decision in the log, cited here as that request item until the recording task lands |

## Functional Requirements

- **FR-1**: The client decides whether the engine is configured only from the engine's own most recent report of its configuration state; it never concludes that the engine is unconfigured, and never names a setting as missing, from a guess of its own, from anything it keeps locally, or from an engine answer that does not state the configuration state.
- **FR-2**: After any configuration change the engine accepts — storing the model key, storing the model address, or removing either — the session's view of whether the engine is configured and of what is still missing matches the engine's report for the state after that change, within the same session, without the owner restarting the client or repeating the change.
- **FR-3**: While the engine reports itself configured, the session presents it as configured everywhere it speaks about configuration: no statement that the engine is not configured is shown, no action is refused as unavailable, and no message is explained as not sent; while the engine reports itself not configured, the delivered unconfigured behaviour applies unchanged.
- **FR-4**: When the engine cannot report its configuration state, the session shows the engine's own failure and treats the state as unknown: it neither states that the engine is unconfigured nor names a setting as missing that the engine did not report, and the owner's next input asks the engine again.
- **FR-5**: Storing the model key and the model address from the session — both through the configuration text actions and through the settings panel — is carried out by the engine's own runtime settings; the session shows the engine's own answers, keeps no copy of the settings itself and imposes no value of its own on the engine's surroundings.
- **FR-6**: When the engine reports itself configured, an ordinary free-text message from the owner is handed to the engine as a model request with the text exactly as typed; the session does not refuse it, reword it or discard it on account of its own view of the configuration state.
- **FR-7**: A free-text message the session explained as not sent because the engine is not configured stays discarded and is never delivered to the engine later, even after the engine becomes configured.
- **FR-8**: The secret model key value never appears on the terminal, in the kept conversation or in the input history, including after the broken-pair explanation and after a refused attempt to store it.
- **FR-9**: When the engine's answer to the owner's message carries the explanation that the model key and endpoint pair does not work and that one of the two is specified incorrectly, naming the model key setting, the model address setting and the address in use, the session shows that explanation as the engine stated it.
- **FR-10**: The session does not replace that explanation with a generic model failure, does not present it as the unconfigured state, and does not hide the setting names or the address in use that the explanation carries.
- **FR-11**: After that explanation the session remains usable: the input is available again, the owner's next action or message is accepted and carried out, and the session has neither ended nor stopped working.
- **FR-12**: When the engine reports a model failure with wording other than a broken key and endpoint pair, the session shows the engine's own wording unchanged, on the interactive session and on the client's non-interactive invocation alike.
- **FR-13**: The behaviour this task delivers — the session's configuration state following the engine, the model key and the model address stored by the engine, the owner's message producing the engine's model call at the configured model address, and the engine's explanation appearing in the session — is proven in a real terminal session of the client against a real engine, on the full product stack.
- **FR-14**: The repository's own checks remain satisfied, and no existing check of the unconfigured state, of the configuration flow, of secret masking or of message delivery is removed, skipped or weakened.
- **FR-15**: The session stays a thin interface: it makes no model call, reads no project files, keeps no configuration copy of its own, and takes the configuration state only from the engine's own report; every configuration read and write still goes through the engine.
- **FR-16**: No duration or time budget or limit is introduced by this task in requirements, acceptance, behaviour, checks or gates, and no already delivered behaviour of the session or of its verification is removed or weakened.

## User Stories

- As the owner, I want the session's view of the engine's configuration to come only from what the engine reports, so that after my model key is accepted the session behaves as configured instead of turning my message away.
- As the owner, I want my ordinary message to reach the engine and the configured model address to receive the engine's call, so that a key or address that does not work is discovered by a real call rather than hidden behind a local refusal.
- As the owner, I want the terminal to show the engine's explanation that the key and endpoint pair does not work and which of the two is specified incorrectly, naming the pair and the address, instead of a vague failure.
- As the owner, I want the session to stay usable after that explanation and to never show my model key, so that I can correct the address or the key and send the message again.

## Acceptance Criteria

- **AC-1**: In a real terminal session where the engine reports itself configured after the model key was stored through the client, the session shows no statement that the engine is not configured, offers the normal action surface, and hands the next message to the engine; the engine read independently reports itself configured.
- **AC-2**: After the owner stores the model key or the model address through the session, the session's view of the configuration state agrees with the engine's report for the state after that change, before any further input and without restarting the session.
- **AC-3**: When the engine reports itself not configured, the session still states the unconfigured state, carries out only configuration, help and exit, explains free text as not sent to the model, and produces no model request.
- **AC-4**: When the engine cannot report its configuration state, the session shows the engine's failure and neither claims the engine is unconfigured nor names a setting as missing that the engine did not report.
- **AC-5**: After the owner stores the model address and then the model key through the session, the engine itself holds both values and reports itself configured, the session shows the engine's answers for both, and no character of the key value appears on the terminal.
- **AC-6**: With the engine reporting itself configured, an ordinary message typed in the session produces a model request at the engine whose text is that message as typed.
- **AC-7**: On an engine reporting itself not configured, free text is explained as not sent and no model request is made; after the engine becomes configured, that refused message is not delivered.
- **AC-8**: No terminal screen, kept conversation or input history contains the model key value.
- **AC-9**: In a real terminal session where the engine makes a real model request to the configured model address and that address refuses the presented credential, the terminal shows the engine's explanation that the key and endpoint pair does not work and that one of the two is specified incorrectly, together with the model key setting name, the model address setting name and the address in use, and shows no generic model failure.
- **AC-10**: The same screen presents the failure as a model failure and not as the unconfigured state, with the normal action surface in place.
- **AC-11**: After the explanation the session accepts a further action from the owner and carries it out, the input stays available, and the session has neither ended nor crashed.
- **AC-12**: A model failure whose wording is not a broken key and endpoint pair is shown in the engine's own words on both the interactive and the non-interactive surface.
- **AC-13**: The declared real-terminal verification of this behaviour and of the configuration lifecycle passes against the client built from this repository and the real engine, with every step judged and none skipped, starting from fully reset state.
- **AC-14**: All repository checks pass, and review confirms that no existing check of the unconfigured state, of the configuration flow, of secret masking or of message delivery was removed, skipped or weakened.
- **AC-15**: Review confirms that the session still makes no model call, reads no project file, keeps no configuration copy of its own, imposes nothing of its own on the engine's surroundings, and takes the configuration state only from the engine's own report.
- **AC-16**: Review confirms that no duration or time budget or limit was introduced and that nothing in this change requires a run or a state reset to fit a duration.

## Work Packages

### 1. The session's configuration state follows the engine's own report
- The client decides whether the engine is configured only from the engine's own most recent report of its configuration state; it never concludes that the engine is unconfigured, and never names a setting as missing, from a guess of its own, from anything it keeps locally, or from an engine answer that does not state the configuration state.
- After any configuration change the engine accepts — storing the model key, storing the model address, or removing either — the session's view of whether the engine is configured and of what is still missing matches the engine's report for the state after that change, within the same session, without the owner restarting the client or repeating the change.
- While the engine reports itself configured, the session presents it as configured everywhere it speaks about configuration: no statement that the engine is not configured is shown, no action is refused as unavailable, and no message is explained as not sent; while the engine reports itself not configured, the delivered unconfigured behaviour applies unchanged.
- When the engine cannot report its configuration state, the session shows the engine's own failure and treats the state as unknown: it neither states that the engine is unconfigured nor names a setting as missing that the engine did not report, and the owner's next input asks the engine again.
- In a real terminal session where the engine reports itself configured after the model key was stored through the client, the session shows no statement that the engine is not configured, offers the normal action surface, and hands the next message to the engine; the engine read independently reports itself configured.
- After the owner stores the model key or the model address through the session, the session's view of the configuration state agrees with the engine's report for the state after that change, before any further input and without restarting the session.
- When the engine reports itself not configured, the session still states the unconfigured state, carries out only configuration, help and exit, explains free text as not sent to the model, and produces no model request.
- When the engine cannot report its configuration state, the session shows the engine's failure and neither claims the engine is unconfigured nor names a setting as missing that the engine did not report.

### 2. Model key and address stored by the engine and owner free text delivered
- Storing the model key and the model address from the session — both through the configuration text actions and through the settings panel — is carried out by the engine's own runtime settings; the session shows the engine's own answers, keeps no copy of the settings itself and imposes no value of its own on the engine's surroundings.
- When the engine reports itself configured, an ordinary free-text message from the owner is handed to the engine as a model request with the text exactly as typed; the session does not refuse it, reword it or discard it on account of its own view of the configuration state.
- A free-text message the session explained as not sent because the engine is not configured stays discarded and is never delivered to the engine later, even after the engine becomes configured.
- The secret model key value never appears on the terminal, in the kept conversation or in the input history, including after the broken-pair explanation and after a refused attempt to store it.
- After the owner stores the model address and then the model key through the session, the engine itself holds both values and reports itself configured, the session shows the engine's answers for both, and no character of the key value appears on the terminal.
- With the engine reporting itself configured, an ordinary message typed in the session produces a model request at the engine whose text is that message as typed.
- On an engine reporting itself not configured, free text is explained as not sent and no model request is made; after the engine becomes configured, that refused message is not delivered.
- No terminal screen, kept conversation or input history contains the model key value.

### 3. A broken model key and endpoint pair explained in the session
- When the engine's answer to the owner's message carries the explanation that the model key and endpoint pair does not work and that one of the two is specified incorrectly, naming the model key setting, the model address setting and the address in use, the session shows that explanation as the engine stated it.
- The session does not replace that explanation with a generic model failure, does not present it as the unconfigured state, and does not hide the setting names or the address in use that the explanation carries.
- After that explanation the session remains usable: the input is available again, the owner's next action or message is accepted and carried out, and the session has neither ended nor stopped working.
- When the engine reports a model failure with wording other than a broken key and endpoint pair, the session shows the engine's own wording unchanged, on the interactive session and on the client's non-interactive invocation alike.
- In a real terminal session where the engine makes a real model request to the configured model address and that address refuses the presented credential, the terminal shows the engine's explanation that the key and endpoint pair does not work and that one of the two is specified incorrectly, together with the model key setting name, the model address setting name and the address in use, and shows no generic model failure.
- The same screen presents the failure as a model failure and not as the unconfigured state, with the normal action surface in place.
- After the explanation the session accepts a further action from the owner and carries it out, the input stays available, and the session has neither ended nor crashed.
- A model failure whose wording is not a broken key and endpoint pair is shown in the engine's own words on both the interactive and the non-interactive surface.

### 4. Real-terminal proof, preservation of existing checks and thin-client scope
- The behaviour this task delivers — the session's configuration state following the engine, the model key and the model address stored by the engine, the owner's message producing the engine's model call at the configured model address, and the engine's explanation appearing in the session — is proven in a real terminal session of the client against a real engine, on the full product stack.
- The repository's own checks remain satisfied, and no existing check of the unconfigured state, of the configuration flow, of secret masking or of message delivery is removed, skipped or weakened.
- The session stays a thin interface: it makes no model call, reads no project files, keeps no configuration copy of its own, and takes the configuration state only from the engine's own report; every configuration read and write still goes through the engine.
- No duration or time budget or limit is introduced by this task in requirements, acceptance, behaviour, checks or gates, and no already delivered behaviour of the session or of its verification is removed or weakened.
- The declared real-terminal verification of this behaviour and of the configuration lifecycle passes against the client built from this repository and the real engine, with every step judged and none skipped, starting from fully reset state.
- All repository checks pass, and review confirms that no existing check of the unconfigured state, of the configuration flow, of secret masking or of message delivery was removed, skipped or weakened.
- Review confirms that the session still makes no model call, reads no project file, keeps no configuration copy of its own, imposes nothing of its own on the engine's surroundings, and takes the configuration state only from the engine's own report.
- Review confirms that no duration or time budget or limit was introduced and that nothing in this change requires a run or a state reset to fit a duration.

## End-to-end Scope

—

## Scope Boundaries

- The Forgel Code client only: how the session reports and gates on the engine's configuration state, how it stores the model key and model address through the engine, how it hands owner free text to the engine, and how it shows the engine's broken key/endpoint explanation.
- Bringing the session's configuration state, its unconfigured notice, its action gating and its free-text gating into exact agreement with the engine's own most recent report, including right after an accepted configuration change in the same session.
- Storing the model key and the model address from the session's configuration surfaces through the engine's own runtime settings, with the secret value kept out of every visible and kept place.
- Handing owner free text to the engine as a model request whenever the engine reports itself configured, and showing the engine's broken-pair explanation unchanged and visibly in the session.
- Keeping the session usable after the explanation, keeping the client's non-interactive wording consistent, and updating or adding client checks without removing or weakening existing ones.
- Proving the behaviour through the declared real-terminal client verification scenarios that cover the configuration lifecycle and the broken key/endpoint pair.
- Changing the engine's model call, its detection of a broken key and endpoint pair, or its explanation wording; that belongs to the engine repository and its own real-terminal proof task.
- Changing the unconfigured-engine rules themselves — only configuration, help and exit work, free text is explained as not sent, the session stays usable — which stay exactly as delivered.
- Adding a connection or configuration surface for the settings that decide which engine the client talks to, a web interface, a new model provider or a new messaging channel.
- Changing the client's display-side masking behaviour or fixing occasional false masking of ordinary words; only the explanation's setting names and address in use must remain visible.
- Introducing any duration or time budget or limit anywhere, or requiring a run or a state reset to fit one.
- Removing, skipping or weakening any existing check or declared end-to-end scenario, including those about the unconfigured state, configuration, secret masking and message delivery.
- A documentation rewrite; only consistency of existing client documentation with the delivered behaviour is judged, and by review of the text.

## Risks

- The observed failure includes the client forcing a missing model key the engine never reported. An engine answer that carries no configuration state must not be read as 'not configured with a missing model key'; narrowing that reading without breaking an engine that reports state only in another form needs care.
- If the engine itself fails to report configured after the key is stored, or fails to deliver the broken-pair explanation, the client change alone cannot make the verification pass; that residual engine defect belongs to the engine-side real-terminal proof task and must not be hidden by a client-side workaround.
- The explanation reaches the screen through the client's display path, which applies masking. Masking must not hide the setting names or the address in use that the requirement says must be visible, while the key value stays hidden; a false mask there would fail the verification.
- The real-terminal verification needs the real stack: a real terminal session, a real engine and a locally reachable stand-in for the external model service that really answers and refuses the credential. A missing capability blocks the verification instead of skipping the scenario.
- A configuration refresh that fails or returns an incomplete answer must not flip a configured engine back to unconfigured; otherwise ordinary messages would again be refused before reaching the engine and the behaviour would regress.
- Existing checks around the unconfigured state, the configuration flow, secret masking and message delivery are extensive; rushing the change to the configuration gate risks removing or weakening them, which is forbidden.
- The real-terminal run can be long; under the owner's prohibition no duration or time limit may be introduced to bound it or the state reset, so a slow environment must be answered by changing the approach, not by adding a budget.
- The owner's message must stay continuously visible while the engine accepts it; changing how a message is handed over must not regress that behaviour.
- The settings panel changes settings through the same state-refresh path as the configuration text actions; a partial change would leave the panel disagreeing with the engine's own report.

## Open Questions

- None.

## Assumptions

- The engine's configuration state and its runtime settings are reachable through the session's normal channel, for a same-machine engine and a remote engine alike; the session is not given a new channel.
- Configured means what the engine reports: a model key present with the model address and the model name resolving to usable values; the client adds no criterion of its own.
- The broken-pair explanation already exists in the engine; this task makes the session show it and stop blocking the owner's message before the engine sees it.
- In the declared verification the configured model address is a locally reachable stand-in for the genuinely external model service that really answers the engine's request and refuses the presented credential; the client never calls it.
- The proof is the engine project's declared real-terminal client verification, which uses the client built from this repository against the real engine; this task does not modify that verification or the engine.
- The session re-reads the engine's configuration state before each request and after each configuration change, and an engine answer that carries no configuration state is treated as unknown rather than as unconfigured.
- The client's own wording stays in the session's language while the engine's explanation is shown in the engine's own words, as delivered.
- The delivered configuration surfaces — the configuration text actions and the settings panel — remain the owner's way to set the model key and the model address; no new action is added.

## Related Documents

- README.md
- docs/engine-contract.md

## Revision History

- 1.0.0 — initial specification for this task.
- 1.1.0 — grouped requirements and acceptance into four cohesive work packages of at most four acceptance criteria each, and restated the text as behaviour only, without commands, paths, technical detail or an automated check.
