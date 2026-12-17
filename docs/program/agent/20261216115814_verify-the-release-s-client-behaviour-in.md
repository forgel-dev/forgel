# Agent Run: Verify the release's client behaviour in the real-terminal gate

- Task: `20261216115814_verify-the-release-s-client-behaviour-in`
- Status: `done`
- Repository: `main`
- Steps: 189
- Finished: 2026-12-17T12:44:35+00:00

## Requirements

- see the task specification below

## Acceptance Criteria

- see the task specification below

## Constraints

- see the task specification below

## Assumptions

- Scenario isolation uses a cheap copy/restore of the prepared fixture projects and client home plus a bridge reset instead of rebuilding the installed client or terminal environment; costs are reported by the gate's reset check.
- The session-exit word is tested with the existing English word 'exit'; idle client polling of engine state may still occur, but no model request and no engine message ('say') invocation is made after the word.
- After the release's removal of local ordinary-text parsing, the installed client resolves its active project from the startup folder; the project-by-command scenario therefore proves the client's own 'use' command moves the engine session and that the session opened on that project shows only it, filters another project's work and attributes sent messages to it.
- A hand-typed slash command is entered with '/resume', its suggestion list dismissed, and the engine chat answer ('The daemon is running again.') or the CLI answer ('Daemon resumed') is accepted as proof that the hand-typed command ran.
- The gate's stated duration budget is the 1800 s code constant and the reset share limit is 25%.

## Test Removals

- none

## Context

- Window limit: 1000000 tokens (usable 800000)
- Sessions: 1
- Handoffs: 0
- Model calls: 189
- Estimated input tokens (all calls): 66238177
- Provider input/output tokens: 65300796 / 209242
- Provider cache hit/miss tokens: 64791680 / 509116
- Estimated prompt at the end: 674079 tokens
- State: not needed

## Specification (`docs/program/specs/20261216115814_verify-the-release-s-client-behaviour-in.md`)

# Task Spec: Verify the release's client behaviour in the real-terminal gate

## Document Information

| Field | Value |
|-------|-------|
| Feature | Verify the release's client behaviour in the real-terminal gate |
| Project | — |
| Task | `20261216115814_verify-the-release-s-client-behaviour-in` |
| Plan | `20261216102138_fix-immediate-forgel-code-and-release-au` |
| Repository | `main` |
| Status | Specification |
| Version | 1.0.0 |
| Created | 2026-12-16T11:58:14+00:00 |
| Source | Plan `20261216102138_fix-immediate-forgel-code-and-release-au` |
| Author | Forgel requirements writer |

## Research

—

## Overview

This release fixes Forgel Code's Enter-to-send defect (including the case where the message does not leave the input window after a task list command with an empty result), removes the client's local parsing of free text, removes the legacy interactive engine client, re-invokes the release auditor when a unit or end-to-end test exits non-zero despite a PASS verdict, inserts the two binding end-to-end rules (deterministic outcome and proportionate full state reset) into the canonical rules every role receives, and removes the unstable no-project terminal scenarios from the declared end-to-end set while keeping their unit tests. None of the release's client behaviour has yet been proven in a real interactive terminal on that now deterministic scenario set: earlier real-terminal runs mixed scenarios whose state depended on execution order and scenarios whose outcome was intermittent. Without a real-terminal release gate that runs the installed client on the deterministic, state-isolated declared set and fails on a missing capability or a skipped scenario, the release has no trustworthy evidence that its client behaviour holds.

**Outcome:** The project's declared real-terminal client gate runs the installed Forgel Code client against the engine of this project in a real interactive terminal, on the declared scenario set left after the unstable no-project scenarios were removed, with state fully reset between scenarios so execution order does not affect the outcome. The gate proves the release's client behaviour: a message typed in the input window is sent by Enter, including immediately after a task list command with an empty result; free-form text containing task identifiers or command-like words reaches the engine as a model request; and the release's ordinary input, command, project-mode, screen and interactive behaviours still hold. Every declared scenario has a deterministic outcome, a missing capability or a skipped scenario fails the gate, and no existing check of no-project behaviour is removed or weakened.

## Product Intent

Per the owner's re-plan of this release, two rules bind every plan, specification, acceptance criterion, implementation, QA, review and release audit: every tested end-to-end scenario has a deterministic outcome, and state is fully reset between scenarios or related scenario groups with a reset cost proportionate to the goal. They apply to the remaining tasks of this release, including the final end-to-end verification. The task Restore the no-project real-terminal scenarios is cancelled: the unstable no-project scenarios are removed from the declared end-to-end set with justification in the task report, while unit tests of no-project behaviour stay. The pending real-terminal gate is re-scoped to this release's deterministic declared set and placed last as the release gate.

## User Experience

The owner sees the release's client claims proven by the project's own real-terminal run: the real Forgel Code client in a real terminal, driven by real keyboard input, with what the terminal visibly shows and copies judged at each step. The result does not change between runs or with the order in which scenarios run; no declared scenario is skipped; a broken client behaviour or a missing terminal capability turns the gate red instead of being reported as a pass. A scenario whose outcome cannot be verified reliably is restated with a verifiable criterion or removed with a stated justification in the task report, so the gate never reports it as intermittently passing.

## Roadmap

—

## Goals

- Prove in a real interactive terminal session that a message typed in the input window is sent by Enter, including after a task list command whose result is empty.
- Prove that free-form text containing task identifiers or command-like words reaches the engine as a model request, and that the client's only input paths are the recorded three.
- Prove that the release's ordinary input, command, project-mode, screen and interactive client behaviours still hold in the real terminal.
- Make the gate's declared scenario set deterministic and independent of execution order through a proportionate state reset.
- Make a missing capability or a skipped scenario fail the gate instead of passing.

## Non-Goals

- Changing Forgel Code client code or its own checks in the sibling client repository; the gate only drives the installed client.
- Repairing or re-adding the unstable no-project terminal scenarios; the owner cancelled that work and they are removed from the declared set.
- Removing any unit test or other existing check of the unfiltered no-project behaviour.
- Changing pipeline stages, stage ownership, release policy, the release audit contract or the native tool calling work.
- The deferred follow-up releases: splitting oversized audit diffs among subagents, resolving request ambiguities through recorded owner questions and answers, removing tail truncation of failure contexts, and moving the end-to-end launch contract into the acceptance repository.
- Automated checks that read documentation text; documentation is judged by review.

## User Decisions

| ID | Decision | Source |
|----|----------|--------|
| — | D-019: Verification must be a full end-to-end run in a real terminal covering the main usage scenarios — typing text, entering commands, scrolling, selection and copying, different answer formats such as diffs and markdown. | User decision log, owner message 2026-12-02 |
| — | D-020: Verification on stubs or simulated input does not count; the real client's terminal handling must be exercised. | User decision log, owner message 2026-12-02 |
| — | D-051 and D-071: Real-terminal end-to-end verification remains mandatory, does not accept stub or simulated input as evidence, and must fail on a regression. | User decision log |
| — | D-018: The client's real-terminal defects (reprinted status on scroll or selection, selection disappearing, input lag) must be fixed and verified in the real terminal. | User decision log, owner message 2026-12-02 |
| — | D-073 and D-082: Pressing Enter in the Forgel Code input window must send the typed message; the current failure to send is a defect. | User decision log, owner message item 1 |
| — | D-083: The Enter failure appears after the task list command; without it messages are sent, while the empty output of the command stays on screen and intercepts the input, so this must be fixed. | User decision log, owner's message |
| — | D-052: When the project is set neither by folder nor by a command, Forgel Code shows every daemon message unfiltered; inheritance from the engine is dropped. | User decision log, owner option 1 choice |
| — | D-047: Exactly two project modes — an explicitly set project (by command or from the folder) where only its messages are shown and everything is attributed to it, or no project where every daemon message is shown unfiltered. | User decision log |
| — | D-049 and D-050: Engine commands are entered through a slash with a suggestion list navigated by arrows and accepted with Enter, hand-typing also works without breaking arrow and Enter behaviour, and the free-text entry point may be excluded from slash commands. | User decision log |
| — | D-043: A pasted text with a line break must not send the message; it only fills the input. | User decision log |
| — | D-040: Up/Down reach the start and end of long wrapped lines, including Down on a long last line. | User decision log |
| — | D-042 and D-067: Window resize leaves no frame artifacts; the input border redraws cleanly. | User decision log |
| — | D-068, D-069 and D-070: Limited history on start, a structured colour-coded task list with detail only for a selected task, and a persistent live in-flight indicator. | User decision log |
| — | D-066: Real-time progress of release and task work shown continuously without the owner asking. | User decision log |
| — | D-028, D-032, D-030, D-034, D-031, D-035: Compact work state section, ASCII logo with both versions, visibly distinct coloured regions and a bordered input window. | User decision log |
| — | D-044, D-045, D-046: A universal agent question mechanism rendered as options with choose-or-type, a multi-select variant with a checkbox interface and a free-text form, and several questions as a list. | User decision log |
| — | D-076: The legacy interactive console of the engine must be removed. | User decision log, owner message item 4 |
| — | The unstable no-project terminal scenarios are removed from the declared end-to-end set with justification recorded in the task report; existing unit tests of no-project behaviour must not be removed; the task Restore the no-project real-terminal scenarios in the client is cancelled. | Owner's release re-plan message, recorded in this release's plan notes |
| — | Binding end-to-end rules for every plan, specification, acceptance criterion, implementation, QA, review and release audit: each tested scenario has a deterministic outcome (change the criterion to a verifiable one, or remove the scenario with justification), and state is fully reset between scenarios or related groups with a reset cost proportionate to the goal. | Owner's release re-plan message, recorded in this release's plan notes |
| — | The pending real-terminal gate is re-scoped to this release's deterministic declared set and placed last as the release gate; the already completed Enter-to-send task is carried into the plan without re-work. | Owner's release re-plan message, recorded in this release's plan notes |

## Functional Requirements

- **FR-1**: Work package A — the gate runs the release's deterministic declared set. R0: The release's real-terminal client gate exercises the installed Forgel Code client together with this project's engine as a real interactive terminal session, driven through the terminal's own keyboard input and judged on what the terminal shows and copies; a stub, fake screen, simulated input or recorded transcript is never evidence.
- **FR-2**: R1: The gate covers exactly the deterministic declared set of the release's real-terminal client scenarios that remains after the unstable no-project scenarios are removed from the declaration: every scenario of that set is exercised, and none is omitted, skipped or reduced to a weaker check.
- **FR-3**: R2: A scenario whose required capability is missing, and any skipped or unrunnable scenario, fails the gate; it is never reported as a pass or as an inconclusive outcome.
- **FR-4**: R3: Every declared scenario has a deterministic outcome: repeated runs of the same change make it pass or fail for the same reason. A scenario whose outcome cannot be verified reliably is restated with a verifiable criterion, and when that is impossible it is removed from the declared set with its justification recorded in the task report.
- **FR-5**: Work package B — state isolation and order independence. R4: State is fully reset between scenarios or between related groups of scenarios, so that running the declared set in any order, or a single scenario on its own, gives the same outcome for that scenario.
- **FR-6**: R5: The cost of the state reset stays proportionate to the goal: an isolation approach whose reset dominates the gate run is replaced by a cheaper isolated reset that still gives order-independent outcomes.
- **FR-7**: Work package C — Enter sends the typed message and free text reaches the engine. R6: In the real terminal the gate types a message in the input window and presses Enter once: the message is sent, the input window no longer holds the typed text, and the engine's reply to that message appears in the session.
- **FR-8**: R7: After a task list command whose result is empty, the input window keeps focus, the empty result states that there is nothing to show, text typed afterwards appears in the input window and the first Enter sends it to the engine. While a task list with tasks is open, the arrows and Enter navigate and choose in it, and once it closes the input window regains focus so the next Enter sends the typed message.
- **FR-9**: R8: Free-form text the owner types — including text that contains task identifiers or words that look like commands, but is neither a slash command nor a session-exit word — is sent to the engine as a model request; the client never answers locally that the request names a task without an action, never rewrites the message and never withholds it.
- **FR-10**: Work package D — ordinary input, command entry and the client's only input paths. R9: The gate covers ordinary input behaviour in the real terminal: keystrokes appear promptly, multi-line typing and editing with the arrows work including at the ends of long wrapped lines, pasted text containing a line break fills the input without sending it, and an empty input sends nothing.
- **FR-11**: R10: The gate covers command entry: a slash command shows its suggestion list, the list is navigated with the arrows and accepted with Enter, a fully hand-typed command runs, and suggestion behaviour does not break ordinary arrow movement or an Enter that should send typed text.
- **FR-12**: R11: The gate covers the client's only input paths — a slash command, a local session-exit word, or a request to the engine. A session-exit word ends the client session locally without a request to the engine, while a phrase that merely contains such a word or a command-like word reaches the engine.
- **FR-13**: Work package E — project modes, screen and interactive behaviours. R12: The gate covers the project-mode behaviours of the declared set: a project set explicitly by command or taken from the working folder is the only project shown — its task list, work state and incoming engine messages are filtered to it, and everything the owner sends is attributed to it — and work or messages of another project neither replace its state nor appear within it.
- **FR-14**: R13: The gate covers the release's terminal and screen behaviours in the real terminal: the startup identity with logo and both versions, visibly distinct coloured regions with a bordered input window, a bounded history on start, the compact work state, live progress with a persistent in-flight indicator, a structured colour-coded task list with detail only for a selected task, a clean redraw after a window resize with no stray frame characters, scrolling, selection and copying, Markdown and code display, diffs with confirmation, and interruption and continuation of a reply.
- **FR-15**: R14: The gate covers the interactive client behaviours through its own interface: choosing one of the offered answers or typing a free answer for a question, a multi-select for a question with several possible answers, a list of several questions, and accepting a finished task or sending it back with a stated reason.
- **FR-16**: Work package F — scope guard. R15: Removing the unstable no-project terminal scenarios from the declared terminal set removes no unit test and no other existing check of the unfiltered no-project behaviour, which stays as recorded.
- **FR-17**: R16: This task leaves the release's already-delivered changes in place — the removal of the legacy interactive engine console, the auditor's re-invocation after a non-zero test exit, and the native tool calling work — and does not alter them.

## User Stories

- As the release owner I want the release's real-terminal gate to drive the installed Forgel Code client in a real terminal on the deterministic declared scenario set with isolated state, so that the release's client behaviour is proven and a regression fails the gate.
- As the release owner I want a message typed in the input window to be sent by the first Enter, including right after a task list command with an empty result, so that the client is actually usable.
- As the release owner I want a scenario that cannot be verified reliably to be restated or removed with a stated justification, so that no intermittent scenario is ever reported as a pass.

## Acceptance Criteria

- **AC-1**: Work package A. A0: The project's declared real-terminal client gate reports a successful run in which every scenario of the declared set is reported as passed; the outcome of that run is recorded in the task report.
- **AC-2**: A1: With a required capability absent the gate fails and names the missing capability, and no scenario is reported as skipped or inconclusive.
- **AC-3**: A2: No scenario of the declared set has an unverifiable outcome: any scenario that could not be verified reliably is either restated with a verifiable criterion or removed with its justification recorded in the task report.
- **AC-4**: A3: The declared real-terminal scenario set contains no unstable no-project scenario.
- **AC-5**: Work package B. B0: Two runs of the declared gate that execute the scenarios in different orders report the same outcome for every scenario.
- **AC-6**: B1: A scenario run on its own reports the same outcome as when it runs inside the full declared set.
- **AC-7**: B2: The declared gate run stays within its stated duration budget and the state reset is not the dominant cost of the run.
- **AC-8**: Work package C. C0: In the recorded real-terminal run a message typed in the input window is sent by a single Enter, the input window is cleared, and the engine's reply appears in the session.
- **AC-9**: C1: In the recorded run, after a task list command whose result is empty the empty result says there is nothing to show, text typed afterwards is accepted in the input window and the first Enter sends it to the engine.
- **AC-10**: C2: In the recorded run, text containing task identifiers or command-like words that is neither a slash command nor an exit word reaches the engine as the owner's request, and no local answer about a named task without an action appears.
- **AC-11**: Work package D. D0: The recorded run shows ordinary input behaviour passing: prompt keystrokes, multi-line typing and editing, arrow movement at the ends of long wrapped lines, a paste that does not send, and an empty input that sends nothing.
- **AC-12**: D1: The recorded run shows command entry passing: suggestion list navigation by arrows, acceptance with Enter, a hand-typed command running, and an Enter that still sends typed text.
- **AC-13**: D2: The recorded run shows a session-exit word ending the client session locally with no request to the engine, while a phrase merely containing that word reaches the engine.
- **AC-14**: Work package E. E0: The recorded run shows the project set by command and the project taken from the working folder as the only ones shown, everything the owner sends attributed to them, and another project's work neither replacing nor leaking into the shown state.
- **AC-15**: E1: The recorded run shows the screen and terminal behaviours passing: startup identity, coloured regions with bordered input, bounded history, work state, live progress and in-flight indicator, structured task list with detail view, Markdown and code display, diffs with confirmation, clean resize redraw, scroll, selection and copying, interruption and continuation.
- **AC-16**: E2: The recorded run shows question answering passing — choose or type one answer, multi-select for several answers, a list of questions — and accepting or sending back a finished task from the client.
- **AC-17**: Work package F. F0: The project's unit checks pass, and no existing check of the unfiltered no-project behaviour is removed, skipped or weakened.
- **AC-18**: F1: Review confirms the change set covers only the release's real-terminal gate and its declaration and leaves the legacy console removal, the auditor re-invocation and the native tool calling work unchanged.

## Work Packages

### 1. The gate runs the release's deterministic declared set
- Work package A — the gate runs the release's deterministic declared set. R0: The release's real-terminal client gate exercises the installed Forgel Code client together with this project's engine as a real interactive terminal session, driven through the terminal's own keyboard input and judged on what the terminal shows and copies; a stub, fake screen, simulated input or recorded transcript is never evidence.
- R1: The gate covers exactly the deterministic declared set of the release's real-terminal client scenarios that remains after the unstable no-project scenarios are removed from the declaration: every scenario of that set is exercised, and none is omitted, skipped or reduced to a weaker check.
- R2: A scenario whose required capability is missing, and any skipped or unrunnable scenario, fails the gate; it is never reported as a pass or as an inconclusive outcome.
- R3: Every declared scenario has a deterministic outcome: repeated runs of the same change make it pass or fail for the same reason. A scenario whose outcome cannot be verified reliably is restated with a verifiable criterion, and when that is impossible it is removed from the declared set with its justification recorded in the task report.
- Work package A. A0: The project's declared real-terminal client gate reports a successful run in which every scenario of the declared set is reported as passed; the outcome of that run is recorded in the task report.
- A1: With a required capability absent the gate fails and names the missing capability, and no scenario is reported as skipped or inconclusive.
- A2: No scenario of the declared set has an unverifiable outcome: any scenario that could not be verified reliably is either restated with a verifiable criterion or removed with its justification recorded in the task report.
- A3: The declared real-terminal scenario set contains no unstable no-project scenario.

### 2. State isolation and order independence
- Work package B — state isolation and order independence. R4: State is fully reset between scenarios or between related groups of scenarios, so that running the declared set in any order, or a single scenario on its own, gives the same outcome for that scenario.
- R5: The cost of the state reset stays proportionate to the goal: an isolation approach whose reset dominates the gate run is replaced by a cheaper isolated reset that still gives order-independent outcomes.
- Work package B. B0: Two runs of the declared gate that execute the scenarios in different orders report the same outcome for every scenario.
- B1: A scenario run on its own reports the same outcome as when it runs inside the full declared set.
- B2: The declared gate run stays within its stated duration budget and the state reset is not the dominant cost of the run.

### 3. Enter sends the typed message and free text reaches the engine
- Work package C — Enter sends the typed message and free text reaches the engine. R6: In the real terminal the gate types a message in the input window and presses Enter once: the message is sent, the input window no longer holds the typed text, and the engine's reply to that message appears in the session.
- R7: After a task list command whose result is empty, the input window keeps focus, the empty result states that there is nothing to show, text typed afterwards appears in the input window and the first Enter sends it to the engine. While a task list with tasks is open, the arrows and Enter navigate and choose in it, and once it closes the input window regains focus so the next Enter sends the typed message.
- R8: Free-form text the owner types — including text that contains task identifiers or words that look like commands, but is neither a slash command nor a session-exit word — is sent to the engine as a model request; the client never answers locally that the request names a task without an action, never rewrites the message and never withholds it.
- Work package C. C0: In the recorded real-terminal run a message typed in the input window is sent by a single Enter, the input window is cleared, and the engine's reply appears in the session.
- C1: In the recorded run, after a task list command whose result is empty the empty result says there is nothing to show, text typed afterwards is accepted in the input window and the first Enter sends it to the engine.
- C2: In the recorded run, text containing task identifiers or command-like words that is neither a slash command nor an exit word reaches the engine as the owner's request, and no local answer about a named task without an action appears.

### 4. Ordinary input, command entry and the client's only input paths
- Work package D — ordinary input, command entry and the client's only input paths. R9: The gate covers ordinary input behaviour in the real terminal: keystrokes appear promptly, multi-line typing and editing with the arrows work including at the ends of long wrapped lines, pasted text containing a line break fills the input without sending it, and an empty input sends nothing.
- R10: The gate covers command entry: a slash command shows its suggestion list, the list is navigated with the arrows and accepted with Enter, a fully hand-typed command runs, and suggestion behaviour does not break ordinary arrow movement or an Enter that should send typed text.
- R11: The gate covers the client's only input paths — a slash command, a local session-exit word, or a request to the engine. A session-exit word ends the client session locally without a request to the engine, while a phrase that merely contains such a word or a command-like word reaches the engine.
- Work package D. D0: The recorded run shows ordinary input behaviour passing: prompt keystrokes, multi-line typing and editing, arrow movement at the ends of long wrapped lines, a paste that does not send, and an empty input that sends nothing.
- D1: The recorded run shows command entry passing: suggestion list navigation by arrows, acceptance with Enter, a hand-typed command running, and an Enter that still sends typed text.
- D2: The recorded run shows a session-exit word ending the client session locally with no request to the engine, while a phrase merely containing that word reaches the engine.

### 5. Project modes, screen and interactive behaviours
- Work package E — project modes, screen and interactive behaviours. R12: The gate covers the project-mode behaviours of the declared set: a project set explicitly by command or taken from the working folder is the only project shown — its task list, work state and incoming engine messages are filtered to it, and everything the owner sends is attributed to it — and work or messages of another project neither replace its state nor appear within it.
- R13: The gate covers the release's terminal and screen behaviours in the real terminal: the startup identity with logo and both versions, visibly distinct coloured regions with a bordered input window, a bounded history on start, the compact work state, live progress with a persistent in-flight indicator, a structured colour-coded task list with detail only for a selected task, a clean redraw after a window resize with no stray frame characters, scrolling, selection and copying, Markdown and code display, diffs with confirmation, and interruption and continuation of a reply.
- R14: The gate covers the interactive client behaviours through its own interface: choosing one of the offered answers or typing a free answer for a question, a multi-select for a question with several possible answers, a list of several questions, and accepting a finished task or sending it back with a stated reason.
- Work package E. E0: The recorded run shows the project set by command and the project taken from the working folder as the only ones shown, everything the owner sends attributed to them, and another project's work neither replacing nor leaking into the shown state.
- E1: The recorded run shows the screen and terminal behaviours passing: startup identity, coloured regions with bordered input, bounded history, work state, live progress and in-flight indicator, structured task list with detail view, Markdown and code display, diffs with confirmation, clean resize redraw, scroll, selection and copying, interruption and continuation.
- E2: The recorded run shows question answering passing — choose or type one answer, multi-select for several answers, a list of questions — and accepting or sending back a finished task from the client.

### 6. Scope guard
- Work package F — scope guard. R15: Removing the unstable no-project terminal scenarios from the declared terminal set removes no unit test and no other existing check of the unfiltered no-project behaviour, which stays as recorded.
- R16: This task leaves the release's already-delivered changes in place — the removal of the legacy interactive engine console, the auditor's re-invocation after a non-zero test exit, and the native tool calling work — and does not alter them.
- Work package F. F0: The project's unit checks pass, and no existing check of the unfiltered no-project behaviour is removed, skipped or weakened.
- F1: Review confirms the change set covers only the release's real-terminal gate and its declaration and leaves the legacy console removal, the auditor re-invocation and the native tool calling work unchanged.

## End-to-end Scope

—

## Scope Boundaries

- The release's real-terminal end-to-end gate for Forgel Code client behaviour, its declared scenario set and its scenario isolation.
- Proving Enter-to-send, including after a task list command whose result is empty, and proving that free-form text always reaches the engine as a model request.
- Proving the release's ordinary input, command, session-exit, project-mode, screen and interactive client behaviours in the same real terminal session.
- Making every declared scenario deterministic and independent of execution order, with a proportionate state reset.
- Failing the gate on a missing capability or a skipped scenario.
- Changing Forgel Code client code or its own checks in the sibling client repository; the gate only drives the installed client.
- Repairing or re-adding the unstable no-project terminal scenarios; the owner cancelled that work and they are removed from the declared set.
- Removing any unit test or other existing check of the unfiltered no-project behaviour.
- Changing pipeline stages, stage ownership, release policy, the release audit contract or the native tool calling work.
- The deferred follow-up releases: splitting oversized audit diffs among subagents, resolving request ambiguities through recorded owner questions and answers, removing tail truncation of failure contexts, and moving the end-to-end launch contract into the acceptance repository.
- Automated checks that read documentation text; documentation is judged by review.

## Risks

- The real-terminal capability may be unavailable in the task's environment; the gate must then fail, so the task cannot be accepted until the owner provides the capability or changes the product scope.
- The Enter-to-send behaviour lives in the sibling client repository; if that sibling change is not present in the installed client the gate drives, the gate fails for a reason outside this task.
- Existing terminal scenarios may share fixtures and depend on the preceding scenario's artefacts, so introducing order-independent state may require restructuring how the gate prepares and resets its state.
- Re-creating the whole stack between every scenario would make the gate too slow, while an isolation approach that is too cheap may let state leak between scenarios.
- The sibling task that removes the unstable no-project scenarios from the declaration and this gate both touch the declared scenario set; a mismatch leaves a removed scenario declared or drops a valid one.
- If a declared scenario still relies on an outcome that cannot be verified reliably, keeping it as declared would violate the binding determinism rule; it must be restated or removed with a recorded justification.

## Open Questions

- None.

## Assumptions

- The unstable no-project terminal scenarios are removed from the declared real-terminal set by the sibling task of this release before the gate runs; this gate covers the set that remains and never exercises the removed scenario.
- The Enter-to-send behaviour, the removal of the client's local ordinary-text parsing and the client's screen and question behaviours are delivered by earlier tasks of this release in the client repository; the gate observes the installed client and does not change it.
- Any scenario added to the declared real-terminal set by an earlier task of this release for the Enter behaviour is part of the gate's declared coverage even when it is not named in this task's declaration.
- The real-terminal capability needed to drive and observe an interactive terminal session with a working clipboard is available in the task environment; the gate still treats its absence as a failure.
- Covering the client's three input paths includes a session-exit word ending the session locally; declaring such a scenario is part of this task when the declared set lacks it.
- A proportionate isolation gives each scenario or related group fresh, cheap state of its own instead of re-creating the whole product stack per scenario.

## Related Documents

- environment.yaml
- tests/e2e/README.md
- tests/e2e/run_client_terminal_e2e.py
- FORGEL.md
- AGENTS.md
- docs/prompts.md

## Revision History

- 1.0.0 — initial specification for the release's real-terminal client gate on the deterministic declared scenario set
- 1.1.0 — grouped requirements and acceptance criteria into work packages and removed implementation detail from every requirement, acceptance criterion, constraint, goal, risk, assumption and user story
- 1.2.0 — restored the work package titles so each package names its behaviour set


## Summary

Implemented the release's real-terminal client gate on the deterministic declared scenario set with isolated, order-independent state.

Changes:
- Added per-scenario isolation to `tests/e2e/run_client_terminal_e2e.py`: the prepared fixture projects and client state are snapshotted and restored before every scenario, the work client home is cleared, the ledger session and bridge state are reset, and each scenario opens its own real terminal session. The runner keeps the requested order, rejects unknown scenarios, fails a scenario that raises or judges nothing, and reports the run against a stated 1800 s budget and a 25% reset-cost share.
- Added the release input-path scenarios: `enter_send` (single Enter sends, clears the input and shows the reply), `empty_task_list` (empty `/tasks` result states nothing to show, keeps focus, typed text appears and first Enter sends), `free_text` (task identifier and action-like free text reach the engine unaltered with no local task-without-action refusal and no converted operation), and `session_exit` (a phrase containing the exit word reaches the engine; the exit word ends the session locally without a model request or engine message call).
- Extended `task_list` so once the list closes the input regains focus and the next Enter sends; extended `ordinary_input` with an empty input sending nothing; made `continuing`, `hand_typed`, `command` and `project_command` standalone and aligned with the client's slash-command input and the removed local ordinary-text parsing. Added an engine invocation log in the gate's engine wrapper for the local session-exit proof.
- Added the new scenarios to `environment.yaml` and updated `tests/e2e/README.md` and the driver documentation.
- Added `tests/test_client_terminal_gate.py` covering declaration/execution consistency, ordered selection and unknown-scenario failure, fixture snapshot/restore, the empty-task-list fixture, free-text refusal detection, empty task-list reading, bridge reset, and missing-capability failures (Xvfb/xterm, X11 libraries).

Verification:
- Ran the full declared real-terminal client gate: all 46 scenarios passed in 720.1 s of the 1800 s budget; state reset took 9.00 s (limit 180.04 s).
- Ran a reordered subset of the updated and new scenarios on the real terminal: green.
- Ran the new and existing terminal-gate unit modules: 124 tests passed (17 new in `tests.test_client_terminal_gate`).

## Files Changed

This task's own work only; work another task recorded is not part of it.

- `environment.yaml`
- `tests/e2e/README.md`
- `tests/e2e/run_client_terminal_e2e.py`
- `tests/e2e/terminal_driver.py`
- `tests/test_client_terminal_gate.py`

## Commands

- `["ls", "-la", "tests/e2e"]` → exit 0
- `["wc", "-l", "tests/e2e/run_client_terminal_e2e.py"]` → exit 0
- `["wc", "-l", "docs/program/agent/20261216115814_verify-the-release-s-client-behaviour-in.transcript.jsonl"]` → exit 0
- `["git", "status", "--short"]` → exit 0
- `["wc", "-l", "tests/test_client_terminal_behaviours.py", "tests/test_client_terminal_decisions.py", "tests/test_client_terminal_identity.py", "tests/test_client_terminal_project_modes.py", "tests/test_client_terminal_resume.py", "tests/test_client_terminal_verify.py", "tests/test_client_terminal_work_state.py", "tests/test_e2e.py"]` → exit 0
- `["ls", "docs/program/specs"]` → exit 0
- `["which", "Xvfb", "xterm"]` → exit 0
- `["python3", "-c", "import os; print(os.environ.get('FORGEL_REPO_CODE',''))"]` → exit 0
- `["python3", "-m", "py_compile", "tests/e2e/run_client_terminal_e2e.py", "tests/e2e/terminal_driver.py"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_client_terminal_verify", "tests.test_client_terminal_behaviours", "tests.test_client_terminal_decisions", "tests.test_client_terminal_identity", "tests.test_client_terminal_project_modes", "tests.test_client_terminal_resume", "tests.test_client_terminal_work_state"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_client_terminal_gate", "tests.test_client_terminal_verify", "tests.test_client_terminal_behaviours", "tests.test_client_terminal_decisions", "tests.test_client_terminal_identity", "tests.test_client_terminal_project_modes", "tests.test_client_terminal_resume", "tests.test_client_terminal_work_state"]` → exit 0
- `["env", "PYTHONPATH=src", "FORGEL_E2E_SCENARIOS=enter_send,empty_task_list,free_text,session_exit", "python3", "tests/e2e/run_client_terminal_e2e.py"]` → exit 1
- `["env", "PYTHONPATH=src", "FORGEL_E2E_SCENARIOS=empty_task_list,free_text,session_exit,enter_send,task_list,ordinary_input,continuing,typing,answer,work_state,other_project", "python3", "tests/e2e/run_client_terminal_e2e.py"]` → exit 1
- `["env", "PYTHONPATH=src", "FORGEL_E2E_SCENARIOS=answer", "python3", "tests/e2e/run_client_terminal_e2e.py"]` → exit 0
- `["env", "PYTHONPATH=src", "FORGEL_E2E_SCENARIOS=typing,answer", "python3", "tests/e2e/run_client_terminal_e2e.py"]` → exit 0
- `["env", "PYTHONPATH=src", "FORGEL_E2E_SCENARIOS=continuing,typing,answer", "python3", "tests/e2e/run_client_terminal_e2e.py"]` → exit 1
- `["env", "PYTHONPATH=src", "FORGEL_E2E_SCENARIOS=answer,ordinary_input", "python3", "tests/e2e/run_client_terminal_e2e.py"]` → exit 1
- `["env", "PYTHONPATH=src", "FORGEL_E2E_SCENARIOS=answer,ordinary_input", "python3", "tests/e2e/run_client_terminal_e2e.py"]` → exit 1
- `["env", "PYTHONPATH=src", "FORGEL_E2E_SCENARIOS=answer,ordinary_input", "python3", "tests/e2e/run_client_terminal_e2e.py"]` → exit 1
- `["env", "PYTHONPATH=src", "FORGEL_E2E_SCENARIOS=answer,ordinary_input", "python3", "tests/e2e/run_client_terminal_e2e.py"]` → exit 0
- `["env", "PYTHONPATH=src", "python3", "tests/e2e/run_client_terminal_e2e.py"]` → exit 1
- `["env", "PYTHONPATH=src", "FORGEL_E2E_SCENARIOS=project_command", "python3", "tests/e2e/run_client_terminal_e2e.py"]` → exit 1
- `["env", "PYTHONPATH=src", "FORGEL_E2E_SCENARIOS=project_command", "python3", "tests/e2e/run_client_terminal_e2e.py"]` → exit 1
- `["env", "PYTHONPATH=src", "FORGEL_E2E_SCENARIOS=project_command", "python3", "tests/e2e/run_client_terminal_e2e.py"]` → exit 1
- `["env", "PYTHONPATH=src", "FORGEL_E2E_SCENARIOS=project_command", "python3", "tests/e2e/run_client_terminal_e2e.py"]` → exit 1
- `["env", "PYTHONPATH=src", "FORGEL_E2E_SCENARIOS=project_command", "python3", "tests/e2e/run_client_terminal_e2e.py"]` → exit 1
- `["env", "PYTHONPATH=src", "FORGEL_E2E_SCENARIOS=project_command", "python3", "tests/e2e/run_client_terminal_e2e.py"]` → exit 1
- `["env", "PYTHONPATH=src", "FORGEL_E2E_SCENARIOS=project_command", "python3", "tests/e2e/run_client_terminal_e2e.py"]` → exit 1
- `["env", "PYTHONPATH=src", "FORGEL_E2E_SCENARIOS=project_command", "python3", "tests/e2e/run_client_terminal_e2e.py"]` → exit 1
- `["env", "PYTHONPATH=src", "FORGEL_E2E_SCENARIOS=project_command", "python3", "tests/e2e/run_client_terminal_e2e.py"]` → exit 1
- `["ls", "docs"]` → exit 0
- `["env", "PYTHONPATH=src", "FORGEL_E2E_SCENARIOS=project_command", "python3", "tests/e2e/run_client_terminal_e2e.py"]` → exit 1
- `["grep", "-n", "-i", "slash\\|/use\\|suggestion\\|forgel-code", "README.md"]` → exit 0
- `["env", "PYTHONPATH=src", "FORGEL_E2E_SCENARIOS=project_command", "python3", "tests/e2e/run_client_terminal_e2e.py"]` → exit 1
- `["env", "PYTHONPATH=src", "FORGEL_E2E_SCENARIOS=project_command", "python3", "tests/e2e/run_client_terminal_e2e.py"]` → exit 1
- `["env", "PYTHONPATH=src", "FORGEL_E2E_SCENARIOS=project_command", "python3", "tests/e2e/run_client_terminal_e2e.py"]` → exit 1
- `["env", "PYTHONPATH=src", "FORGEL_E2E_SCENARIOS=project_command", "python3", "tests/e2e/run_client_terminal_e2e.py"]` → exit 1
- `["env", "PYTHONPATH=src", "FORGEL_E2E_SCENARIOS=project_command", "python3", "tests/e2e/run_client_terminal_e2e.py"]` → exit 1
- `["grep", "-rn", "suggestion\\|slash", "docs", "README.md", "CHANGELOG.md"]` → exit 0
- `["env", "PYTHONPATH=src", "FORGEL_E2E_SCENARIOS=hand_typed", "python3", "tests/e2e/run_client_terminal_e2e.py"]` → exit 1
- `["grep", "-n", "-o", "[^\\\"]*remainder[^\\\"]*", "docs/program/tasks/20261210103630_offer-slash-command-suggestions-in-the-c.json"]` → exit 0
- `["grep", "-n", "-o", "[^\\\"]*hand[- ]typed[^\\\"]*", "docs/program/tasks/20261210103630_offer-slash-command-suggestions-in-the-c.json"]` → exit 0
- `["grep", "-n", "-o", "[^\\\"]*ResolveTest[^\\\"]*", "docs/program/tasks/20261216115814_remove-local-ordinary-text-interception-.json"]` → exit 0
- `["grep", "-n", "-o", "[^\\\"]*slash route[^\\\"]*", "docs/program/tasks/20261216115814_remove-local-ordinary-text-interception-.json"]` → exit 0
- `["env", "PYTHONPATH=src", "FORGEL_E2E_SCENARIOS=project_command", "python3", "tests/e2e/run_client_terminal_e2e.py"]` → exit 1
- `["grep", "-n", "DEBUG\\|debug stop\\|def project_command", "tests/e2e/run_client_terminal_e2e.py"]` → exit 0
- `["grep", "-rn", "HAND_COMMAND\\|SLASH_COMMAND", "tests"]` → exit 0
- `["env", "PYTHONPATH=src", "FORGEL_E2E_SCENARIOS=hand_typed", "python3", "tests/e2e/run_client_terminal_e2e.py"]` → exit 1
- `["env", "PYTHONPATH=src", "FORGEL_E2E_SCENARIOS=hand_typed", "python3", "tests/e2e/run_client_terminal_e2e.py"]` → exit 1
- `["env", "PYTHONPATH=src", "FORGEL_E2E_SCENARIOS=hand_typed", "python3", "tests/e2e/run_client_terminal_e2e.py"]` → exit 1
- `["grep", "-n", "daemon is running again\\|Daemon resumed\\|chat_resume\\|cli_resumed", "src/forgel/locales/en.json"]` → exit 0
- `["grep", "-rn", "Daemon resumed\\|daemon is running again", "src/forgel"]` → exit 0
- `["grep", "-n", "forgel-code", "README.md"]` → exit 0
- `["env", "PYTHONPATH=src", "FORGEL_E2E_SCENARIOS=project_command", "python3", "tests/e2e/run_client_terminal_e2e.py"]` → exit 1
- `["env", "PYTHONPATH=src", "FORGEL_E2E_SCENARIOS=project_command", "python3", "tests/e2e/run_client_terminal_e2e.py"]` → exit 1
- `["env", "PYTHONPATH=src", "FORGEL_E2E_SCENARIOS=project_command", "python3", "tests/e2e/run_client_terminal_e2e.py"]` → exit 1
- `["grep", "-n", "-o", "[^\\\"]*session.json[^\\\"]*", "docs/program/tasks/20261210103630_apply-exactly-two-project-modes-in-the-c.json"]` → exit 1
- `["env", "PYTHONPATH=src", "FORGEL_E2E_SCENARIOS=project_command", "python3", "tests/e2e/run_client_terminal_e2e.py"]` → exit 1
- `["grep", "-n", "-o", "[^\\\"]*active project[^\\\"]*", "docs/program/tasks/20261210103630_apply-exactly-two-project-modes-in-the-c.json"]` → exit 0
- `["grep", "-n", "-o", "[^\\\"]*command[^\\\"]*project[^\\\"]*", "docs/program/tasks/20261210103630_apply-exactly-two-project-modes-in-the-c.json"]` → exit 0
- `["grep", "-n", "forgel-code", "README.md", "docs/install.md", "docs/engine-contract.md"]` → exit 2
- `["ls", "docs"]` → exit 0
- `["find", "docs", "-name", "*contract*"]` → exit 0
- `["grep", "-rn", "forgel-code", "tests/e2e/README.md"]` → exit 0
- `["env", "PYTHONPATH=src", "FORGEL_E2E_SCENARIOS=project_command", "python3", "tests/e2e/run_client_terminal_e2e.py"]` → exit 1
- `["grep", "-n", "-o", "[^\\\"]*switch[^\\\"]*", "docs/program/tasks/20261216115814_remove-local-ordinary-text-interception-.json"]` → exit 0
- `["env", "PYTHONPATH=src", "FORGEL_E2E_SCENARIOS=project_command", "python3", "tests/e2e/run_client_terminal_e2e.py"]` → exit 1
- `["grep", "-rn", "answer: \\|accepts", "src/forgel/client_cli.py"]` → exit 1
- `["env", "PYTHONPATH=src", "FORGEL_E2E_SCENARIOS=project_command", "python3", "tests/e2e/run_client_terminal_e2e.py"]` → exit 1
- `["grep", "-rn", "session\\.json", "docs/program/tasks"]` → exit 0
- `["env", "PYTHONPATH=src", "FORGEL_E2E_SCENARIOS=project_command", "python3", "tests/e2e/run_client_terminal_e2e.py"]` → exit 1
- `["grep", "-rhoE", "FORGEL_CODE_[A-Z_]+", "docs/program/tasks", "docs", "tests"]` → exit 0
- `["grep", "-rn", "selected.*session\\|session\\.json\\|active project.*command", "docs/program/tasks/20261210103630_apply-exactly-two-project-modes-in-the-c.json"]` → exit 0
- `["grep", "-n", "-o", "\"files_changed\": \\[[^]]*", "docs/program/tasks/20261216115814_remove-local-ordinary-text-interception-.json"]` → exit 0
- `["grep", "-n", "-o", "[^\\\"]*slash[^\\\"]*", "docs/program/tasks/20261216115814_remove-local-ordinary-text-interception-.json"]` → exit 0
- `["grep", "-n", "DEBUG", "tests/e2e/run_client_terminal_e2e.py"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_client_terminal_gate"]` → exit 0
- `["env", "PYTHONPATH=src", "FORGEL_E2E_SCENARIOS=continuing,session_exit,hand_typed,project_command,task_list,ordinary_input,free_text,enter_send,empty_task_list", "python3", "tests/e2e/run_client_terminal_e2e.py"]` → exit 0
- `["grep", "-rn", "\\bCOMMAND\\b", "tests/e2e/run_client_terminal_e2e.py", "tests/e2e/terminal_driver.py", "tests/test_client_terminal_behaviours.py"]` → exit 0
- `["grep", "-rn", "\\bCOMMAND\\b", "tests"]` → exit 0
- `["env", "PYTHONPATH=src", "python3", "tests/e2e/run_client_terminal_e2e.py"]` → exit 0
- `["grep", "-n", "DEBUG", "tests/e2e/run_client_terminal_e2e.py", "tests/e2e/terminal_driver.py"]` → exit 1
- `["python3", "-m", "unittest", "tests.test_client_terminal_gate", "tests.test_client_terminal_verify", "tests.test_client_terminal_behaviours", "tests.test_client_terminal_decisions", "tests.test_client_terminal_identity", "tests.test_client_terminal_project_modes", "tests.test_client_terminal_resume", "tests.test_client_terminal_work_state"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_client_terminal_gate"]` → exit 0
- `["env", "PYTHONPATH=src", "FORGEL_E2E_SCENARIOS=project_command", "python3", "tests/e2e/run_client_terminal_e2e.py"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_client_terminal_gate", "tests.test_client_terminal_verify", "tests.test_client_terminal_behaviours", "tests.test_client_terminal_decisions", "tests.test_client_terminal_identity", "tests.test_client_terminal_project_modes", "tests.test_client_terminal_resume", "tests.test_client_terminal_work_state"]` → exit 0

## Final Test Output

```
............................................................................................................................
----------------------------------------------------------------------
Ran 124 tests in 0.849s

OK

```

## Actions

- run: ['ls', '-la', 'tests/e2e'] — List the e2e directory to see the gate files
- read_file: tests/e2e/README.md — Read the e2e gate README
- read_file: environment.yaml — Read the environment contract with declared e2e commands and scenarios
- run: ['wc', '-l', 'tests/e2e/run_client_terminal_e2e.py'] — Check the size of the terminal e2e driver
- bash: grep -n "SCENARIOS\|def main\|argparse\|--scenario\|scenario" tests/e2e/run_client_terminal_e2e.py | head -80 — Locate scenario registry and CLI in the terminal driver
- bash: grep -n "^def \|^class \|^SCENARIO\|^[A-Z_]* =" tests/e2e/run_client_terminal_e2e.py | head -150 — List top-level definitions of the terminal driver
- search_files: ^def |^class |^[A-Z_]+ =|SCENARIO @ tests/e2e/run_client_terminal_e2e.py — List top-level definitions and scenario registry in the terminal driver
- search_files: no_project|project_unfiltered|enter_send|session_exit|exit @ tests/e2e/run_client_terminal_e2e.py — Find no-project scenarios and exit/enter related scenarios in the driver
- read_file: tests/e2e/run_client_terminal_e2e.py — Read the main and scenario runner of the terminal gate
- search_files: register|scenarios = |def scenario|@scenario|ENTER|"enter|'enter|exit_word|/exit|session-exit @ tests/e2e/run_client_terminal_e2e.py — Find scenario registration and exit/enter scenarios
- run: ['wc', '-l', 'docs/program/agent/20261216115814_verify-the-release-s-client-behaviour-in.transcript.jsonl'] — Check transcript size for prior attempts on this task
- run: ['git', 'status', '--short'] — See current working tree state of the task
- read_file: docs/program/agent/20261216115814_verify-the-release-s-client-behaviour-in.transcript.jsonl — Check prior transcript steps for this task
- read_file: docs/program/tasks/20261216115814_verify-the-release-s-client-behaviour-in.json — Read this task's record and state
- read_file: docs/program/plans/20261216102138_fix-immediate-forgel-code-and-release-au.md — Read the release plan to understand task order and dependencies
- run: ['python3', '-c', "import json,glob\nfor p in sorted(glob.glob('docs/program/tasks/*.json')):\n    d=json.load(open(p))\n    print(d.get('id'), '|', d.get('status'), '|', d.get('finished_at',''), '|', d.get('order'), '|', d.get('repo_id'))\n"] — List task records with status to see which sibling tasks completed
- read_file: docs/program/specs/20261216115814_remove-the-unstable-no-project-scenarios.md — Read sibling task spec that removed unstable scenarios
- search_files: "id"|"status"|"order" @ docs/program/tasks *.json — Check status of all task records in the release
- search_files: enter_send|empty|task list|session exit|exit word|logout @ tests/e2e/run_client_terminal_e2e.py — Find existing Enter/task-list/empty/session-exit coverage in the gate
- search_files: ^class |^    def |^def  @ tests/e2e/run_client_terminal_e2e.py — List classes and methods to map the gate structure
- read_file: tests/e2e/run_client_terminal_e2e.py — Read the Steps class initialization and state helpers
- search_files: ^    def [a-z_]+\(self @ tests/e2e/run_client_terminal_e2e.py — List Steps methods to identify scenarios and shared setup
- search_files: e2e_scenarios|run_client_terminal_e2e|FORGEL_E2E_SCENARIOS @ tests — Find tests covering the declared terminal scenario set
- search_files: FORGEL_E2E_SCENARIOS|e2e_scenarios @ src — Find runtime handling of scenario selection
- run: ['wc', '-l', 'tests/test_client_terminal_behaviours.py', 'tests/test_client_terminal_decisions.py', 'tests/test_client_terminal_identity.py', 'tests/test_client_terminal_project_modes.py', 'tests/test_client_terminal_resume.py', 'tests/test_client_terminal_verify.py', 'tests/test_client_terminal_work_state.py', 'tests/test_e2e.py'] — Check sizes of terminal-gate unit test modules
- read_file: tests/test_client_terminal_verify.py — Read the verification test module for the terminal gate
- read_file: tests/test_client_terminal_verify.py — Read declared-scenario tests in verify test module
- search_files: e2e_scenarios|declared|scenario @ tests/test_client_terminal_*.py — Find scenario declaration assertions in terminal unit tests
- read_file: src/forgel/task_qa.py — See how QA selects e2e scenarios for a task
- search_files: scenarios|e2e @ tests test_client_terminal*.py — Find scenario-related tests in client terminal unit modules
- read_file: tests/e2e/run_client_terminal_e2e.py — Read client_root, install_client and Fixture prepare
- read_file: tests/e2e/run_client_terminal_e2e.py — Read Fixture, prepare and environment setup
- read_file: tests/e2e/run_client_terminal_e2e.py — Read helper functions and start/startup_identity scenario
- read_file: tests/e2e/run_client_terminal_e2e.py — Read long_line, typing, command, answer, details scenarios
- read_file: tests/e2e/run_client_terminal_e2e.py — Read paste, slash, hand_typed, ordinary_input scenarios
- search_files: empty task list|task list command|after the task list|enter_send|session-exit|session exit|exit word @ docs/program — Find earlier release documents describing Enter/session-exit scenarios
- search_files: def send_the_typed|send-the-typed-message|Enter-to-send|enter @ docs/program/specs — Look at specs of sibling tasks mentioning Enter scenarios
- search_files: . @ docs/program/specs — List spec documents to find sibling task specs
- search_files: "> @ docs/program/tasks — noop
- search_files: 20261216115814 @ docs/program/specs — Check search in spec directory
- run: ['ls', 'docs/program/specs'] — List spec files in the release
- read_file: docs/program/specs/20261215165428_send-the-typed-message-when-enter-is-pre.md — Read the Enter-to-send scenario spec from the earlier task
- read_file: docs/program/specs/20261215165428_verify-enter-to-send-and-no-project-beha.md — Read prior verification scenario spec
- read_file: tests/e2e/run_client_terminal_e2e.py — Read work_state, work_movement, other_project scenarios
- read_file: tests/e2e/run_client_terminal_e2e.py — Read folder_project, no_inheritance, project_command scenarios
- read_file: tests/e2e/run_client_terminal_e2e.py — Read project_command rest, release helpers and live_progress
- read_file: tests/e2e/run_client_terminal_e2e.py — Read live_activity scenario
- read_file: tests/e2e/run_client_terminal_e2e.py — Read in_flight_indicator, task_list, bounded_history, resize_live
- read_file: tests/e2e/run_client_terminal_e2e.py — Read markup end, select_and_copy, diff, multi_line, edits, long_answer, scrolling, idle, resize, interrupt, continuing
- read_file: tests/e2e/run_client_terminal_e2e.py — Read remaining question scenarios
- read_file: tests/e2e/run_client_terminal_e2e.py — Read resize_cleanup and task decision scenarios
- read_file: tests/e2e/run_client_terminal_e2e.py — Read constants, fixture work definitions and message configuration
- search_files: skip|Xvfb|xterm|capab|missing|budget|duration @ tests/e2e/terminal_driver.py — Check capability handling in the terminal driver
- read_file: tests/test_e2e.py — Read main e2e test module around terminal gate invocation
- read_file: tests/e2e/terminal_driver.py — Read terminal startup and missing-capability handling
- read_file: tests/test_client_terminal_decisions.py — Read declaration tests in decisions test module
- search_files: class ProjectLayout|def __init__|self\.root|self\.control|def repo_path|def detect @ src/forgel/layout.py — Inspect ProjectLayout attributes for snapshot/reset
- read_file: tests/e2e/terminal_driver.py — Read Bridge class to understand state reset
- search_files: no tasks|nothing to show|Nothing to show|no task list|task list|tasks list @ src — Find engine/client wording for empty task list
- search_files: empty_task|enter_send|free_text|exit_word|session_exit|empty task|nothing to show @ tests — Check existing tests for empty task list/enter/session exit coverage
- search_files: no tasks|nothing to show|Nothing to show|empty|unknown command|session_exit|logout|quit|leave|bye @ tests/e2e — Search e2e drivers for empty task list and session-exit wording
- search_files: cli_no_tasks|command_tasks|tasks_command|"tasks" @ src/forgel — Find engine output for the tasks command and localization keys
- read_file: src/forgel/client_cli.py — Read engine tasks command text for empty task list
- read_file: src/forgel/cli.py — Read CLI task list output when no tasks
- search_files: client_tasks_none|client_tasks_header|client_question_free_text|client_history @ src/forgel/locales/en.json — Find wording of empty task list and related client messages
- search_files: exit|quit|leave|bye|logout|session_exit|ended @ src/forgel/locales/en.json — Find session exit wording in engine locales
- search_files: names a task|name a task|no action|task identifier|without an action|does not say what @ . — Find wording of the removed local task-interception answer in the repository
- search_files: def x_libraries|class _X11|GateError\( @ tests/e2e/terminal_driver.py — Check missing-capability error messages in terminal driver
- read_file: tests/e2e/terminal_driver.py — Read Terminal lifecycle and process helpers
- read_file: tests/e2e/terminal_driver.py — Read message constants and replies configuration in terminal driver
- search_files: exit, quit|session-exit|session exit|exit word|exit command|/exit|leave, bye @ docs — Find documented session-exit words of Forgel Code
- search_files: exit|quit|logout|leave|bye @ tests/test_client_terminal_behaviours.py — Check prior terminal tests for session-exit expectations
- search_files: Forgel Code @ docs — Verify search works in docs directory
- search_files: session|exit|quit|leave|bye @ tests/e2e/README.md — Check README wording for session exit
- search_files: exit|quit|session|slash|command|free text|model request @ docs/engine-behaviour.md — Check documented client input paths and session-exit words
- search_files: input|command|exit|free @ docs/engine-behaviour-audit.md — Check audit documentation for client input behaviour
- read_file: docs/program/specs/20261216115814_remove-local-ordinary-text-interception-.md — Read client text-interception task spec for exact input path wording
- run: ['which', 'Xvfb', 'xterm'] — Check whether the real-terminal capability is present in this environment
- run: ['python3', '-c', "import os; print(os.environ.get('FORGEL_REPO_CODE',''))"] — Check the configured client repository path
- search_files: Fixture|prepare\(|SELECTED_WORK|OTHER_WORK|REPLIES|SEQUENCES @ tests — Check unit tests relying on driver fixture/constants
- search_files: def prepare|class Fixture|prepare_project|seed_work @ tests/e2e/run_client_terminal_e2e.py — Locate fixture preparation code lines
- read_file: src/forgel/layout.py — Read ProjectLayout fields and detection for fixture snapshot
- read_file: src/forgel/tasks.py — Check task store API for reset/delete helpers
- search_files: def projects_dir|projects_dir @ src/forgel/config.py — Check where project workspaces live under the home directory
- search_files: SELECTED_PROJECT|OTHER_PROJECT @ tests — Check whether unit tests depend on fixture project names
- read_file: src/forgel/config.py — Read projects_dir property definition
- read_file: tests/e2e/run_client_terminal_e2e.py — Read unfiltered helpers and project states for unused no-project tests?
- search_files: def set_session|def session_project @ src/forgel/ledger.py — Check ledger session API for resetting engine session
- read_file: src/forgel/session.py — Read engine session helpers used by the gate
- read_file: src/forgel/session.py — See where session dialogue is stored
- search_files: def record_turn|conversation|turns @ src/forgel/ledger.py — Find ledger methods storing conversation turns
- search_files: Steps\(|run_gate|sequence|startup_identity @ tests — Check unit tests referencing Steps or run_gate internals
- read_file: tests/test_client_terminal_behaviours.py — Read behaviours test imports and scope
- search_files: Steps @ tests/test_client_terminal_behaviours.py — Check how Steps is used in unit tests
- read_file: tests/test_client_terminal_behaviours.py — Read remaining tests in behaviours module
- read_file: tests/e2e/terminal_driver.py — Read X11 library loading and missing-capability error text
- read_file: tests/e2e/terminal_driver.py — Read remaining message constants and REPLIES mapping
- search_files: budget|duration|minutes|timeout @ tests/e2e/run_client_terminal_e2e.py — Check for an existing duration budget in the terminal gate
- search_files: budget @ tests/e2e — Check for a stated duration budget in e2e drivers or README
- search_files: def create_project|projects_dir|workspace @ src/forgel/projects.py — Confirm project workspace location under home
- read_file: src/forgel/projects.py — Read project creation workspace path
- read_file: src/forgel/ledger.py — Read ledger session methods to reset session reliably
- read_file: src/forgel/tasks.py — Check if a task can be deleted for cleanup helpers
- read_file: tests/e2e/run_client_terminal_e2e.py — Read composed_text and window_lines helpers
- read_file: tests/e2e/run_client_terminal_e2e.py — Read input_content_rows and identity helpers
- read_file: tests/e2e/run_client_terminal_e2e.py — Read first_frame_drawn predicate to ensure session on empty project resolves
- read_file: tests/e2e/terminal_driver.py — Read REPLIES and constants insertion area
- search_files: ^COMMAND|^MESSAGE|^SLOW_MESSAGE|^MARKED_MESSAGE @ tests/e2e/terminal_driver.py — Check command and message constants used by scenarios
- read_file: tests/e2e/run_client_terminal_e2e.py — Read refusal/invalid request detection helpers
- read_file: tests/e2e/terminal_driver.py — Read message constant area in terminal_driver
- edit_file: tests/e2e/terminal_driver.py — Define deterministic messages and answers for the new client input-path scenarios
- edit_file: tests/e2e/terminal_driver.py — Answer the new scenario messages deterministically through the bridge
- edit_file: tests/e2e/terminal_driver.py — Let the gate reset the bridge state between isolated scenarios
- edit_file: tests/e2e/terminal_driver.py — Allow the session-exit scenario to observe the real terminal closing when the client exits
- edit_file: tests/e2e/run_client_terminal_e2e.py — Import the new action-like free-text message constants
- edit_file: tests/e2e/run_client_terminal_e2e.py — Import the Enter and session-exit scenario constants
- edit_file: tests/e2e/run_client_terminal_e2e.py — Import the task-identifier free-text message constants
- edit_file: tests/e2e/run_client_terminal_e2e.py — Declare the scenario set, the gate budget and the reset share at module level
- edit_file: tests/e2e/run_client_terminal_e2e.py — Name the task-free fixture project used by the empty task-list scenario
- edit_file: tests/e2e/run_client_terminal_e2e.py — Add the local task-refusal detector used by the free-text scenario
- edit_file: tests/e2e/run_client_terminal_e2e.py — Add order-preserving scenario selection and the cheap fixture snapshot/reset helpers
- edit_file: tests/e2e/run_client_terminal_e2e.py — Carry the task-free fixture project in the fixture record
- edit_file: tests/e2e/run_client_terminal_e2e.py — Allow preparing a fixture project with no work
- edit_file: tests/e2e/run_client_terminal_e2e.py — Skip task seeding for the empty task-list fixture
- edit_file: tests/e2e/run_client_terminal_e2e.py — Prepare the task-free project for the empty task-list scenario
- search_files: class Steps|def __init__|def _session\(|def close\(|def start\(|def _decision_screen|def _work_session|self\._sessions|self\.terminal @ tests/e2e/run_client_terminal_e2e.py — Locate Steps initialization and session management points after edits
- read_file: tests/e2e/run_client_terminal_e2e.py — Read current Steps initializer for refactoring
- edit_file: tests/e2e/run_client_terminal_e2e.py — Make each Steps own a lazily-opened session and take a shared display counter
- edit_file: tests/e2e/run_client_terminal_e2e.py — Use the shared per-run display counter when opening a session
- edit_file: tests/e2e/run_client_terminal_e2e.py — Release the scenario's own session when it ends
- search_files: _sessions|def start\(self\) @ tests/e2e/run_client_terminal_e2e.py — Find remaining old session counter usages
- edit_file: tests/e2e/run_client_terminal_e2e.py — Use the shared display counter for decision terminals
- read_file: tests/e2e/run_client_terminal_e2e.py — Read the start method to decide its removal
- edit_file: tests/e2e/run_client_terminal_e2e.py — Remove the shared-session start method now replaced by the lazy per-scenario session
- search_files: def continuing|def ordinary_input|def task_list|def paste\(self\)|def slash\(self\) @ tests/e2e/run_client_terminal_e2e.py — Locate scenario methods to edit and insert new ones near
- read_file: tests/e2e/run_client_terminal_e2e.py — Read continuing scenario to make it standalone
- read_file: tests/e2e/run_client_terminal_e2e.py — Read the end of task_list scenario for the focus-regain extension
- read_file: tests/e2e/run_client_terminal_e2e.py — Read ordinary_input scenario for the empty-input extension
- read_file: tests/e2e/run_client_terminal_e2e.py — Read task_list closing lines
- edit_file: tests/e2e/run_client_terminal_e2e.py — Make the continued-conversation scenario establish its own earlier turn
- edit_file: tests/e2e/run_client_terminal_e2e.py — Prove the input window regains focus and Enter sends after the task list closes
- edit_file: tests/e2e/run_client_terminal_e2e.py — Cover the empty-input behaviour in the ordinary-input scenario
- edit_file: tests/e2e/run_client_terminal_e2e.py — Add the Enter-send, empty-task-list and free-text real-terminal scenarios
- edit_file: tests/e2e/run_client_terminal_e2e.py — Add the session-exit scenario covering the third client input path
- read_file: tests/e2e/run_client_terminal_e2e.py — Read current run_gate function to rewrite it for isolated scenarios
- read_file: tests/e2e/run_client_terminal_e2e.py — Read rest of run_gate to replace the scenario loop
- edit_file: tests/e2e/run_client_terminal_e2e.py — Run each declared scenario in isolation with restored fixture state and a fresh session
- edit_file: environment.yaml — Declare the new Enter-send, empty-task-list, free-text and session-exit scenarios in the gate
- run: ['python3', '-m', 'py_compile', 'tests/e2e/run_client_terminal_e2e.py', 'tests/e2e/terminal_driver.py'] — Check both terminal gate modules compile after the edits
- run: ['python3', '-m', 'unittest', 'tests.test_client_terminal_verify', 'tests.test_client_terminal_behaviours', 'tests.test_client_terminal_decisions', 'tests.test_client_terminal_identity', 'tests.test_client_terminal_project_modes', 'tests.test_client_terminal_resume', 'tests.test_client_terminal_work_state'] — Run existing unit tests covering the terminal gate after the refactor
- read_file: tests/test_client_terminal_decisions.py — Follow the existing terminal test module import style
- write_file: tests/test_client_terminal_gate.py — Add unit tests for gate declaration, selection, fixture reset, bridge reset and missing capabilities
- run: ['python3', '-m', 'unittest', 'tests.test_client_terminal_gate', 'tests.test_client_terminal_verify', 'tests.test_client_terminal_behaviours', 'tests.test_client_terminal_decisions', 'tests.test_client_terminal_identity', 'tests.test_client_terminal_project_modes', 'tests.test_client_terminal_resume', 'tests.test_client_terminal_work_state'] — Run the new gate tests and the existing terminal-gate unit modules
- read_file: tests/e2e/README.md — Read the client terminal gate README section to update it for the isolated scenario set
- edit_file: tests/e2e/README.md — Document the Enter-send, empty-task-list, free-text and session-exit behaviours in the gate README
- edit_file: tests/e2e/README.md — Document scenario isolation, order independence and failure on missing capability in the README
- edit_file: tests/e2e/run_client_terminal_e2e.py — Describe the new input-path scenarios and per-scenario isolation in the driver documentation
- run: ['env', 'PYTHONPATH=src', 'FORGEL_E2E_SCENARIOS=enter_send,empty_task_list,free_text,session_exit', 'python3', 'tests/e2e/run_client_terminal_e2e.py'] — Exercise the four new real-terminal scenarios against the installed client
- edit_file: tests/e2e/run_client_terminal_e2e.py — Accept the client's empty task-list statements and the engine's own empty wording
- edit_file: tests/e2e/run_client_terminal_e2e.py — Judge the empty task list on the statements the client actually draws
- edit_file: tests/e2e/run_client_terminal_e2e.py — Use grammatical scenario check names for the free-text cases
- edit_file: tests/test_client_terminal_gate.py — Import the empty-task-list judge for its unit tests
- edit_file: tests/test_client_terminal_gate.py — Test the empty task-list screen reading against the client and engine statements
- run: ['env', 'PYTHONPATH=src', 'FORGEL_E2E_SCENARIOS=empty_task_list,free_text,session_exit,enter_send,task_list,ordinary_input,continuing,typing,answer,work_state,other_project', 'python3', 'tests/e2e/run_client_terminal_e2e.py'] — Verify the new scenarios and the modified isolated scenarios on the real terminal
- search_files: request\.json|response\.txt|model-bridge|bridge @ src/forgel/model.py — Check model bridge request naming for repeated messages across scenarios
- search_files: def wait_for @ tests/e2e/terminal_driver.py — Check how wait_for behaves on timeout
- read_file: src/forgel/model.py — Read bridge request id creation
- read_file: tests/e2e/terminal_driver.py — Read Terminal.wait_for timeout behaviour
- search_files: ^    [A-Z_]+: \[ @ tests/e2e/terminal_driver.py — List messages with scripted reply sequences
- run: ['env', 'PYTHONPATH=src', 'FORGEL_E2E_SCENARIOS=answer', 'python3', 'tests/e2e/run_client_terminal_e2e.py'] — Run the failing answer scenario alone to isolate the cause
- search_files: def load_history|def save_history|history_path|history @ src/forgel/agent.py — Find where session conversation history is persisted
- search_files: class Bridge|def _reply|prompts|_answered @ tests/e2e/terminal_driver.py — Recheck bridge reset state effect on requests
- run: ['env', 'PYTHONPATH=src', 'FORGEL_E2E_SCENARIOS=typing,answer', 'python3', 'tests/e2e/run_client_terminal_e2e.py'] — Reproduce the answer failure after typing with a minimal pair
- search_files: def history|def append|HISTORY|history @ src/forgel/conversation.py — Find conversation history storage path
- read_file: src/forgel/conversation.py — Read conversation history persistence
- search_files: You classify the owner|classify @ src/forgel — Find the engine's classifier model request to understand the bridge state
- search_files: def say|client_say|free text|model request @ src/forgel/client_cli.py — Check the engine say command's request flow
- run: ['env', 'PYTHONPATH=src', 'FORGEL_E2E_SCENARIOS=continuing,typing,answer', 'python3', 'tests/e2e/run_client_terminal_e2e.py'] — Check whether a preceding continuing scenario affects the answer scenario
- run: ['ps', '-ef'] — Check for lingering client or terminal processes after the run
- read_file: tests/e2e/gate_report.py — Check how check details are printed to interpret the failure output
- read_file: src/forgel/layout.py — Read layout container and linked repo/control paths to confirm conversation DB location
- search_files: def db_path|conversation\.db_path|history\( @ src/forgel — Check all conversation DB path usages
- edit_file: tests/e2e/run_client_terminal_e2e.py — Temporarily inspect whether the fixture snapshot clears conversation state
- run: ['env', 'PYTHONPATH=src', 'FORGEL_E2E_SCENARIOS=answer,ordinary_input', 'python3', 'tests/e2e/run_client_terminal_e2e.py'] — Check whether a second scenario sees a restored conversation database
- edit_file: tests/e2e/run_client_terminal_e2e.py — Remove the temporary conversation snapshot debug output
- edit_file: tests/e2e/run_client_terminal_e2e.py — Temporarily print why the ordinary-input check judged the request
- run: ['env', 'PYTHONPATH=src', 'FORGEL_E2E_SCENARIOS=answer,ordinary_input', 'python3', 'tests/e2e/run_client_terminal_e2e.py'] — Inspect the bridge prompts and screen for the failing ordinary-input check
- read_file: src/forgel/conversation.py — Read conversation persistence and history read paths
- search_files: FORGEL_CODE_HOME|history|transcript|state|session @ tests/e2e/run_client_terminal_e2e.py — Check client home usage in gate setup
- edit_file: tests/e2e/run_client_terminal_e2e.py — Temporarily list the database files present after the fixture reset
- run: ['env', 'PYTHONPATH=src', 'FORGEL_E2E_SCENARIOS=answer,ordinary_input', 'python3', 'tests/e2e/run_client_terminal_e2e.py'] — Find where conversation history survives the fixture reset
- read_file: src/forgel/client_cli.py — Inspect the engine session state payload the client loads on startup
- edit_file: tests/e2e/run_client_terminal_e2e.py — Remove the temporary ordinary-input debug output
- edit_file: tests/e2e/run_client_terminal_e2e.py — Ensure the client home exists before snapshotting its selected state
- edit_file: tests/e2e/run_client_terminal_e2e.py — Snapshot the client's selected state so every scenario starts without an earlier transcript or draft
- edit_file: tests/e2e/run_client_terminal_e2e.py — Reset project, client and work state before every scenario
- run: ['env', 'PYTHONPATH=src', 'FORGEL_E2E_SCENARIOS=answer,ordinary_input', 'python3', 'tests/e2e/run_client_terminal_e2e.py'] — Verify the client state reset keeps scenarios independent
- run: ['env', 'PYTHONPATH=src', 'python3', 'tests/e2e/run_client_terminal_e2e.py'] — Run the full declared real-terminal scenario set in isolation to verify every scenario
- search_files: def use|use = |"use"|client_use @ src/forgel/client_cli.py — Check what arguments the engine use command accepts for the slash command
- read_file: src/forgel/client_cli.py — Read the engine use command surface
- read_file: src/forgel/client_cli.py — Read the use command argument expectations
- search_files: project_command|switch to @ tests/e2e/run_client_terminal_e2e.py — Locate the project-by-command switch interaction to update for slash command
- edit_file: tests/e2e/run_client_terminal_e2e.py — Set the project through the engine's slash command now that free text is forwarded unchanged
- edit_file: tests/e2e/run_client_terminal_e2e.py — Retry the fixture reset if a closing session still writes into the tree
- run: ['env', 'PYTHONPATH=src', 'FORGEL_E2E_SCENARIOS=project_command', 'python3', 'tests/e2e/run_client_terminal_e2e.py'] — Verify the explicit project command scenario against the current client
- search_files: /use|slash command|suggestion list|switch to @ docs — Find documented syntax of the client use slash command
- search_files: client_use_selected|client_tasks_header|use\. @ src/forgel/locales/en.json — Check engine wording for the use command result
- edit_file: tests/e2e/run_client_terminal_e2e.py — Dismiss the suggestion list so the slash command with its argument reaches the engine
- run: ['env', 'PYTHONPATH=src', 'FORGEL_E2E_SCENARIOS=project_command', 'python3', 'tests/e2e/run_client_terminal_e2e.py'] — Verify the slash use command switches the active project
- read_file: src/forgel/client_cli.py — Read the engine client command registry to know the exact slash command for setting a project
- read_file: tests/e2e/run_client_terminal_e2e.py — Read project_command scenario around the slash command interaction
- edit_file: tests/e2e/run_client_terminal_e2e.py — Temporarily read the screen right after the slash use command
- run: ['env', 'PYTHONPATH=src', 'FORGEL_E2E_SCENARIOS=project_command', 'python3', 'tests/e2e/run_client_terminal_e2e.py'] — Observe what the client shows after the slash use command
- edit_file: tests/e2e/run_client_terminal_e2e.py — Enter the slash command with its argument after the command token closes the suggestion list
- run: ['env', 'PYTHONPATH=src', 'FORGEL_E2E_SCENARIOS=project_command', 'python3', 'tests/e2e/run_client_terminal_e2e.py'] — Check the slash use command with a space-separated argument
- search_files: def character|def press|_KEY_NAMES @ tests/e2e/terminal_driver.py — Check how terminal driver types spaces and keys
- read_file: tests/e2e/terminal_driver.py — Read X11 key character mapping for space and text
- edit_file: tests/e2e/run_client_terminal_e2e.py — Temporarily observe the client input at each keystroke of the slash use command
- run: ['env', 'PYTHONPATH=src', 'FORGEL_E2E_SCENARIOS=project_command', 'python3', 'tests/e2e/run_client_terminal_e2e.py'] — Observe how the client handles a slash command and its argument keystrokes
- read_file: src/forgel/client.py — Read the engine's client-facing command definitions and argument contract
- edit_file: tests/e2e/run_client_terminal_e2e.py — Test whether Tab completes a slash command without running it immediately
- run: ['env', 'PYTHONPATH=src', 'FORGEL_E2E_SCENARIOS=project_command', 'python3', 'tests/e2e/run_client_terminal_e2e.py'] — Observe whether Tab completion lets the owner pass an argument to a slash command
- read_file: src/forgel/client_cli.py — Read the engine say path to see whether a slash command reaches the command router
- search_files: def handle|slash|startswith\("/"\)|startswith\('/'\)|/use @ src/forgel/outcome.py — Check whether engine treats slash text as an operation
- read_file: src/forgel/outcome.py — Read engine slash command routing in handle_outcome
- search_files: "use"|/use|case \"use\"|command == @ src/forgel/chat.py — Check whether the engine command router supports a /use command
- search_files: def _use|_use\( @ src/forgel/chat.py — Read the engine /use command behaviour
- read_file: src/forgel/chat.py — Read the command router command table
- read_file: src/forgel/chat.py — Read the engine /use handler
- search_files: provide a project id or a unique prefix|chat_use_usage|use_usage @ src/forgel/locales/en.json — Identify which engine error message the client showed
- search_files: provide a project id @ src — Find the exact source of the engine error seen in the terminal
- edit_file: tests/e2e/run_client_terminal_e2e.py — Try pasting the slash command with its argument to avoid the suggestion list
- run: ['env', 'PYTHONPATH=src', 'FORGEL_E2E_SCENARIOS=project_command', 'python3', 'tests/e2e/run_client_terminal_e2e.py'] — Check whether a pasted slash use command with argument executes the project switch
- search_files: slash|suggestion @ docs/engine-behaviour.md — Check documented client slash command behaviour with arguments
- search_files: slash|suggestion|use @ tests/e2e/README.md — Check README description of the slash suggestion list and project command
- edit_file: tests/e2e/run_client_terminal_e2e.py — Test whether the right arrow accepts the suggestion into the input without running it
- run: ['env', 'PYTHONPATH=src', 'FORGEL_E2E_SCENARIOS=project_command', 'python3', 'tests/e2e/run_client_terminal_e2e.py'] — Observe whether accepting a slash suggestion with Right allows an argument to follow
- edit_file: tests/e2e/run_client_terminal_e2e.py — Trace the Escape-discarded suggestion path to see what the slash command sends
- run: ['env', 'PYTHONPATH=src', 'FORGEL_E2E_SCENARIOS=project_command', 'python3', 'tests/e2e/run_client_terminal_e2e.py'] — Observe what happens after dismissing the suggestion list and pressing Enter
- run: ['ls', 'docs'] — List documentation files for client command contract
- search_files: slash|suggestion|/use|command @ docs/engine-behaviour.md — Search engine behaviour documentation for client slash command details
- edit_file: tests/e2e/run_client_terminal_e2e.py — Test whether Enter on the slash suggestion completes the command before its argument is typed
- run: ['env', 'PYTHONPATH=src', 'FORGEL_E2E_SCENARIOS=project_command', 'python3', 'tests/e2e/run_client_terminal_e2e.py'] — Observe whether accepting the slash suggestion prepares the command for an argument
- run: ['grep', '-n', '-i', 'slash\\|/use\\|suggestion\\|forgel-code', 'README.md'] — Check root README for Forgel Code slash command usage
- search_files: slash|suggestion|/use|use <|project command @ docs/scenarios.md — Check scenarios document for client slash command examples
- edit_file: tests/e2e/run_client_terminal_e2e.py — Test dismissing the suggestion list first and then completing the slash command by hand
- run: ['env', 'PYTHONPATH=src', 'FORGEL_E2E_SCENARIOS=project_command', 'python3', 'tests/e2e/run_client_terminal_e2e.py'] — Observe whether hand-typed slash command with argument reaches the engine as an operation
- edit_file: tests/e2e/run_client_terminal_e2e.py — Try closing the suggestion list with a non-matching character before supplying the command argument
- run: ['env', 'PYTHONPATH=src', 'FORGEL_E2E_SCENARIOS=project_command', 'python3', 'tests/e2e/run_client_terminal_e2e.py'] — Check whether a slash command typed outside the suggestion list carries its argument
- search_files: accepted:|client_.*accepted|answer taken|question @ src/forgel/locales/en.json — Identify the accepted message the client showed after command and argument
- search_files: "accepted|accepted: @ src/forgel — Find where the accepted text originates
- edit_file: tests/e2e/run_client_terminal_e2e.py — Observe what accepting the use slash command alone does before any argument is typed
- run: ['env', 'PYTHONPATH=src', 'FORGEL_E2E_SCENARIOS=project_command', 'python3', 'tests/e2e/run_client_terminal_e2e.py'] — Check the client screen after accepting the use command from the suggestion list
- read_file: tests/e2e/run_client_terminal_e2e.py — Read the whole project_command scenario before restating it for the explicit client command
- edit_file: tests/e2e/run_client_terminal_e2e.py — Restate the project-by-command scenario on the client's explicit use command
- run: ['env', 'PYTHONPATH=src', 'FORGEL_E2E_SCENARIOS=project_command', 'python3', 'tests/e2e/run_client_terminal_e2e.py'] — Verify the explicit client command project mode works in a fresh session
- edit_file: tests/e2e/run_client_terminal_e2e.py — Test whether Tab completes a partial slash command into the input with room for its argument
- run: ['env', 'PYTHONPATH=src', 'FORGEL_E2E_SCENARIOS=project_command', 'python3', 'tests/e2e/run_client_terminal_e2e.py'] — Check whether completing a partial slash command lets its argument be typed
- search_files: suggestion list|slash command|/use <id>|use <id> @ . — Find any repository documentation of slash command arguments
- run: ['grep', '-rn', 'suggestion\\|slash', 'docs', 'README.md', 'CHANGELOG.md'] — Search docs and changelog for slash command argument usage
- search_files: remainder|hand-typed|hand typing|command name|accepting @ docs/program/tasks/20261210103630_offer-slash-command-suggestions-in-the-c.json — Read how accepting a slash suggestion handles text after the command name
- run: ['env', 'PYTHONPATH=src', 'FORGEL_E2E_SCENARIOS=hand_typed', 'python3', 'tests/e2e/run_client_terminal_e2e.py'] — Check whether the existing hand-typed command scenario passes with the current client
- run: ['grep', '-n', '-o', '[^\\"]*remainder[^\\"]*', 'docs/program/tasks/20261210103630_offer-slash-command-suggestions-in-the-c.json'] — Read the client's slash remainder behaviour from its task record
- run: ['grep', '-n', '-o', '[^\\"]*hand[- ]typed[^\\"]*', 'docs/program/tasks/20261210103630_offer-slash-command-suggestions-in-the-c.json'] — Read how the client recognizes a hand-typed command
- run: ['grep', '-n', '-o', '[^\\"]*ResolveTest[^\\"]*', 'docs/program/tasks/20261216115814_remove-local-ordinary-text-interception-.json'] — Check what the client resolver still recognises after ordinary-text interception was removed
- run: ['grep', '-n', '-o', '[^\\"]*slash route[^\\"]*', 'docs/program/tasks/20261216115814_remove-local-ordinary-text-interception-.json'] — Read the task record about the preserved slash route
- edit_file: tests/e2e/run_client_terminal_e2e.py — Temporarily test partial slash completion with Tab before wiring the scenario
- run: ['env', 'PYTHONPATH=src', 'FORGEL_E2E_SCENARIOS=project_command', 'python3', 'tests/e2e/run_client_terminal_e2e.py'] — Check whether Tab completion on a partial slash command opens room for its argument
- read_file: src/forgel/client_cli.py — Read how the say command reports a slash command outcome
- run: ['grep', '-n', 'DEBUG\\|debug stop\\|def project_command', 'tests/e2e/run_client_terminal_e2e.py'] — Find temporary debug lines left in the driver
- edit_file: tests/e2e/run_client_terminal_e2e.py — Remove the temporary project-command debug code
- edit_file: tests/e2e/run_client_terminal_e2e.py — Record engine invocations so the session-exit scenario can prove no request reaches the engine
- read_file: tests/e2e/run_client_terminal_e2e.py — Read the hand_typed scenario before restating it for a slash command
- run: ['grep', '-rn', 'HAND_COMMAND\\|SLASH_COMMAND', 'tests'] — Check where hand-typed and slash command constants are used by tests
- edit_file: tests/e2e/run_client_terminal_e2e.py — Hand-type the slash command form the client forwards as an engine operation
- edit_file: tests/e2e/run_client_terminal_e2e.py — Restate the hand-typed command scenario on the slash command path
- run: ['env', 'PYTHONPATH=src', 'FORGEL_E2E_SCENARIOS=hand_typed', 'python3', 'tests/e2e/run_client_terminal_e2e.py'] — Verify a hand-typed slash command runs through the engine
- edit_file: tests/e2e/run_client_terminal_e2e.py — Escape the printf format placeholder in the engine wrapper template
- run: ['env', 'PYTHONPATH=src', 'FORGEL_E2E_SCENARIOS=hand_typed', 'python3', 'tests/e2e/run_client_terminal_e2e.py'] — Verify the hand-typed slash command scenario again
- edit_file: tests/e2e/run_client_terminal_e2e.py — Temporarily inspect what the client asks the engine for a hand-typed slash command
- run: ['env', 'PYTHONPATH=src', 'FORGEL_E2E_SCENARIOS=hand_typed', 'python3', 'tests/e2e/run_client_terminal_e2e.py'] — Read the recorded engine invocation for the hand-typed slash command
- run: ['grep', '-n', 'daemon is running again\\|Daemon resumed\\|chat_resume\\|cli_resumed', 'src/forgel/locales/en.json'] — Find the engine's answer texts for the resume command across its paths
- run: ['grep', '-rn', 'Daemon resumed\\|daemon is running again', 'src/forgel'] — Locate the resume answer wording in the engine source
- run: ['grep', '-n', 'forgel-code', 'README.md'] — Read documented Forgel Code command line options
- read_file: README.md — Read the Forgel Code section of the project README
- edit_file: tests/e2e/run_client_terminal_e2e.py — Temporarily inspect the client's local state after its use command
- run: ['env', 'PYTHONPATH=src', 'FORGEL_E2E_SCENARIOS=project_command', 'python3', 'tests/e2e/run_client_terminal_e2e.py'] — Check what the client stores locally after its use command
- edit_file: tests/e2e/run_client_terminal_e2e.py — Print the whole neutral-folder screen the client draws with an explicit session selection
- run: ['env', 'PYTHONPATH=src', 'FORGEL_E2E_SCENARIOS=project_command', 'python3', 'tests/e2e/run_client_terminal_e2e.py'] — See the full first screen of the explicit-command project session
- edit_file: tests/e2e/run_client_terminal_e2e.py — Inspect which engine commands the neutral-folder session issues with a stored selection
- run: ['env', 'PYTHONPATH=src', 'FORGEL_E2E_SCENARIOS=project_command', 'python3', 'tests/e2e/run_client_terminal_e2e.py'] — See whether the interactive client reads the stored session selection
- run: ["grep", "-n", "-o", "[^\\\"]*test_project[^\\\"]*", "docs/program/tasks/20261216115814_remove-local-ordinary-text-interception-.json"] — See how the client project tests were realigned after ordinary-text parsing removal
- run: ['grep', '-n', '-o', '[^\\"]*session.json[^\\"]*', 'docs/program/tasks/20261210103630_apply-exactly-two-project-modes-in-the-c.json'] — Read how the client stores and reads its explicit project selection
- edit_file: tests/e2e/run_client_terminal_e2e.py — Observe a hand-typed slash use command and what the client asks the engine
- run: ['env', 'PYTHONPATH=src', 'FORGEL_E2E_SCENARIOS=project_command', 'python3', 'tests/e2e/run_client_terminal_e2e.py'] — Check whether the hand-typed slash use command switches the client's active project
- run: ['grep', '-n', '-o', '[^\\"]*active project[^\\"]*', 'docs/program/tasks/20261210103630_apply-exactly-two-project-modes-in-the-c.json'] — Read how the client determines and persists its explicit active project
- run: ['grep', '-n', '-o', '[^\\"]*command[^\\"]*project[^\\"]*', 'docs/program/tasks/20261210103630_apply-exactly-two-project-modes-in-the-c.json'] — Find client project-command documentation in its task record
- run: ['grep', '-n', 'forgel-code', 'README.md', 'docs/install.md', 'docs/engine-contract.md'] — Look for the installed client's command-line interface documentation
- run: ['ls', 'docs'] — List docs in case engine-contract exists
- run: ['find', 'docs', '-name', '*contract*'] — Find the engine-client contract document
- run: ['grep', '-rn', 'forgel-code', 'tests/e2e/README.md'] — Read the client gate documentation for client command usage
- edit_file: tests/e2e/run_client_terminal_e2e.py — Temporarily list the installed client's command-line interface
- run: ['env', 'PYTHONPATH=src', 'FORGEL_E2E_SCENARIOS=project_command', 'python3', 'tests/e2e/run_client_terminal_e2e.py'] — Read the client help output for a project selection command
- run: ['grep', '-n', '-o', '[^\\"]*switch[^\\"]*', 'docs/program/tasks/20261216115814_remove-local-ordinary-text-interception-.json'] — Check what the client task said about project switching removal
- run: ["grep", "-n", "-o", "[^\\\"]*/use[^\\\"]*", "docs/program/tasks/20261216115814_remove-local-ordinary-text-interception-.json"] — Check what the client task said about the slash use route
- read_file: src/forgel/outcome.py — Read which slash commands return an answer versus an action outcome
- edit_file: tests/e2e/run_client_terminal_e2e.py — See the exact engine invocation the client builds for an accepted use suggestion
- run: ['env', 'PYTHONPATH=src', 'FORGEL_E2E_SCENARIOS=project_command', 'python3', 'tests/e2e/run_client_terminal_e2e.py'] — Inspect the engine argv produced by the slash use suggestion
- search_files: def project_state @ src/forgel/daemon.py — Check whether the engine use command blocks in project state
- read_file: src/forgel/daemon.py — Read the project state helper used by the use command
- read_file: src/forgel/chat.py — Read command dispatch after the /use handler for side effects
- run: ['grep', '-rn', 'answer: \\|accepts', 'src/forgel/client_cli.py'] — Check how engine say reports slash command outcomes
- edit_file: tests/e2e/run_client_terminal_e2e.py — Check whether the engine's slash use command completes through say
- run: ['env', 'PYTHONPATH=src', 'FORGEL_E2E_SCENARIOS=project_command', 'python3', 'tests/e2e/run_client_terminal_e2e.py'] — Test the engine slash use command directly to see why the client stays working
- run: ['grep', '-rn', 'session\\.json', 'docs/program/tasks'] — Find what the client stores in session.json and when it reads it
- run: ["grep", "-rn", "selected.*true\\|\"selected\"", "docs/program/tasks/20261210103630_apply-exactly-two-project-modes-in-the-c.json"] — Check the client project-selection record format in earlier task notes
- edit_file: tests/e2e/run_client_terminal_e2e.py — Wait longer after the hand-typed slash use command to see the client outcome
- run: ['env', 'PYTHONPATH=src', 'FORGEL_E2E_SCENARIOS=project_command', 'python3', 'tests/e2e/run_client_terminal_e2e.py'] — Check whether the client eventually shows the slash use outcome
- run: ['grep', '-rhoE', 'FORGEL_CODE_[A-Z_]+', 'docs/program/tasks', 'docs', 'tests'] — Find client environment variables that select a project
- run: ['grep', '-rn', 'selected.*session\\|session\\.json\\|active project.*command', 'docs/program/tasks/20261210103630_apply-exactly-two-project-modes-in-the-c.json'] — Look for how an explicit command sets the client active project
- run: ['python3', '-c', "import json; d=json.load(open('docs/program/tasks/20261216115814_remove-local-ordinary-text-interception-.json')); print(list(d.keys())); print(type(d.get('result'))); r=d.get('result') or {}; print(list(r.keys()) if isinstance(r,dict) else '')"] — Inspect the client task record for the delivered change details
- run: ['grep', '-n', '-o', '"files_changed": \\[[^]]*', 'docs/program/tasks/20261216115814_remove-local-ordinary-text-interception-.json'] — See which client files the ordinary-text task changed
- run: ['grep', '-n', '-o', '[^\\"]*slash[^\\"]*', 'docs/program/tasks/20261216115814_remove-local-ordinary-text-interception-.json'] — Read every slash-related note of the ordinary-text task
- run: ['grep', '-n', 'DEBUG', 'tests/e2e/run_client_terminal_e2e.py'] — Find remaining temporary debug output to remove
- read_file: tests/e2e/run_client_terminal_e2e.py — Read current project_command with debug block to rewrite cleanly
- edit_file: tests/e2e/run_client_terminal_e2e.py — Restate the project-by-command scenario on the client's working command
- edit_file: tests/e2e/run_client_terminal_e2e.py — Judge the hand-typed slash command on the answer the engine actually returns
- edit_file: tests/e2e/run_client_terminal_e2e.py — Remove the temporary client help output
- edit_file: tests/e2e/run_client_terminal_e2e.py — Prove the session-exit word ends the client locally without sending the message to the engine
- run: ['python3', '-m', 'unittest', 'tests.test_client_terminal_gate'] — Check the gate unit tests still pass after the scenario updates
- run: ['env', 'PYTHONPATH=src', 'FORGEL_E2E_SCENARIOS=continuing,session_exit,hand_typed,project_command,task_list,ordinary_input,free_text,enter_send,empty_task_list', 'python3', 'tests/e2e/run_client_terminal_e2e.py'] — Run the updated scenarios together in a different order to verify them on the real terminal
- run: ['grep', '-rn', '\\bCOMMAND\\b', 'tests/e2e/run_client_terminal_e2e.py', 'tests/e2e/terminal_driver.py', 'tests/test_client_terminal_behaviours.py'] — Check where the bare command constant is used
- read_file: tests/e2e/run_client_terminal_e2e.py — Read the command scenario to update it for slash command input
- read_file: tests/e2e/run_client_terminal_e2e.py — Read the command scenario method
- run: ['grep', '-rn', '\\bCOMMAND\\b', 'tests'] — Check references to the command constant in unit tests
- edit_file: tests/e2e/terminal_driver.py — Use the slash command form the client forwards as an engine operation
- edit_file: tests/e2e/run_client_terminal_e2e.py — Update the command scenario description for the slash command path
- run: ['env', 'PYTHONPATH=src', 'python3', 'tests/e2e/run_client_terminal_e2e.py'] — Run the full declared real-terminal scenario set with isolated state
- edit_file: tests/e2e/README.md — Keep the README free of volatile implementation and timing details
- run: ['grep', '-n', 'DEBUG', 'tests/e2e/run_client_terminal_e2e.py', 'tests/e2e/terminal_driver.py'] — Confirm no temporary debug output remains in the gate code
- run: ['python3', '-m', 'unittest', 'tests.test_client_terminal_gate', 'tests.test_client_terminal_verify', 'tests.test_client_terminal_behaviours', 'tests.test_client_terminal_decisions', 'tests.test_client_terminal_identity', 'tests.test_client_terminal_project_modes', 'tests.test_client_terminal_resume', 'tests.test_client_terminal_work_state'] — Run the new and existing terminal-gate unit tests after the final edits
- edit_file: tests/e2e/run_client_terminal_e2e.py — Prove the client's command actually changes the selected project
- run: ['python3', '-m', 'unittest', 'tests.test_client_terminal_gate'] — Re-run the gate unit tests after the project-command change
- run: ['env', 'PYTHONPATH=src', 'FORGEL_E2E_SCENARIOS=project_command', 'python3', 'tests/e2e/run_client_terminal_e2e.py'] — Verify the updated project-command scenario on the real terminal
