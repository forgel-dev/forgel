# Agent Run: Verify the release's client behaviour in the real-terminal gate

- Task: `20261216115814_verify-the-release-s-client-behaviour-in`
- Status: `done`
- Repository: `main`
- Steps: 196
- Finished: 2026-12-17T12:58:41+00:00

## Requirements

- see the task specification below

## Acceptance Criteria

- see the task specification below

## Constraints

- see the task specification below

## Assumptions

- The documentation fix removes the implementation-specific environment description rather than updating the fixture count, since the documentation rules forbid such volatile detail.

## Test Removals

- none

## Context

- Window limit: 1000000 tokens (usable 800000)
- Sessions: 1
- Handoffs: 0
- Model calls: 196
- Estimated input tokens (all calls): 66656569
- Provider input/output tokens: 65621442 / 211723
- Provider cache hit/miss tokens: 65084032 / 537410
- Estimated prompt at the end: 62652 tokens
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

Fixed the remaining review defect in tests/e2e/README.md: the client terminal gate section no longer states that the run prepares two temporary projects with their git fixtures or names local environment details; it now describes the run's isolated fixtures, client state, display, terminal emulator and installed client without the incorrect count or volatile local detail. No code changed in this attempt; the terminal-gate unit modules (124 tests) still pass.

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
- `["git", "diff", "--", "tests/e2e/README.md"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_client_terminal_gate", "tests.test_client_terminal_verify", "tests.test_client_terminal_behaviours", "tests.test_client_terminal_decisions", "tests.test_client_terminal_identity", "tests.test_client_terminal_project_modes", "tests.test_client_terminal_resume", "tests.test_client_terminal_work_state"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_client_terminal_gate", "tests.test_client_terminal_verify", "tests.test_client_terminal_behaviours", "tests.test_client_terminal_decisions", "tests.test_client_terminal_identity", "tests.test_client_terminal_project_modes", "tests.test_client_terminal_resume", "tests.test_client_terminal_work_state"]` → exit 0

## Final Test Output

```
............................................................................................................................
----------------------------------------------------------------------
Ran 124 tests in 1.024s

OK

```

## Actions

- read_file: tests/e2e/README.md — The only remaining review defect is in this edited document.
- edit_file: tests/e2e/README.md — Remove the incorrect count of fixture projects and the local-environment detail the review forbids.
- edit_file: tests/e2e/README.md — Remove the incorrect fixture count and local-environment detail from the edited document.
- bash: git diff -- tests/e2e/README.md — Review the documentation change as a whole for any remaining stale or volatile detail.
- run: ['git', 'diff', '--', 'tests/e2e/README.md'] — Review this task's documentation edits for any other stale or volatile detail.
- run: ['python3', '-m', 'unittest', 'tests.test_client_terminal_gate', 'tests.test_client_terminal_verify', 'tests.test_client_terminal_behaviours', 'tests.test_client_terminal_decisions', 'tests.test_client_terminal_identity', 'tests.test_client_terminal_project_modes', 'tests.test_client_terminal_resume', 'tests.test_client_terminal_work_state'] — Confirm the terminal-gate unit modules still pass after the documentation fix.
