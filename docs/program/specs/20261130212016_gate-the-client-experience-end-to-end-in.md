# Task Spec: Gate the client experience end to end in a real terminal

## Document Information

| Field | Value |
|-------|-------|
| Feature | Gate the client experience end to end in a real terminal |
| Project | — |
| Task | `20261130212016_gate-the-client-experience-end-to-end-in` |
| Plan | `20261130205813_forgel-code-interactive-agent-environmen` |
| Repository | `main` |
| Status | Specification |
| Version | 1.0.0 |
| Created | 2026-11-30T21:20:16+00:00 |
| Source | Plan `20261130205813_forgel-code-interactive-agent-environmen` |
| Author | Forgel requirements writer |

## Research

—

## Overview

The repository already proves the request-and-answer contract with the interactive terminal client, but every existing verification feeds request lines in and captures the process output. A client that quietly falls back to a line-based ask-answer console therefore still passes, and nothing on the engine side notices. Verification inside the client cannot see this either, because it never drives a real terminal. Without a terminal-driven gate that goes red on regression, the milestone can be declared complete while the shipped product is again a console wrapper.

**Outcome:** The repository's program-level verification contains a scenario that drives the interactive client inside a real terminal session, decides green only from the terminal session it observed, and returns a non-zero result whenever interactive behaviour regresses. The scenario covers keyboard editing, input history, multiline and large pasted input, an answer that becomes visible while it is still being produced, an answer rendered as marked-up text, visible actions and tool calls with their targets, results and order, and a file change presented as a diff and confirmed or rejected inside the session. A red verdict names the behaviour that was not observed, a line-based control session is reported red by the same check so the gate cannot be vacuous, and every check the repository declared before this task keeps its previous result.

## Product Intent

Forgel Code must be a real interactive agent environment over the Forgel engine, functionally comparable to Claude Code by the 20/80 principle — the key requirement every previous iteration failed by shipping a linear ask-answer console. The engine stays the only authority for the work; therefore the engine's own verification is the place where the interactive experience is proven end to end, so that a regression cannot be accepted.

## User Experience

The owner does not watch this gate; the owner experiences its effect. When the interactive client stops behaving like a terminal application — keystrokes no longer edit the input, history stops working, a large paste is lost, the answer appears only after it is finished, actions and tool calls become invisible, or a file change is applied without a visible diff and an in-session answer — the work is refused by the repository's own verification instead of the owner finding a console wrapper after installing it.

## Roadmap

—

## Goals

- Make the repository's own verification refuse an interactive client that has regressed to a line-based ask-answer console.
- Exercise the client in a real terminal session, from key-level input to what the screen shows, rather than as piped streams.
- Prove keyboard editing and input history inside one continuous session.
- Prove a multiline request and a large pasted request reach the agent unaltered.
- Prove the answer becomes visible while it is still being produced and that markup is rendered rather than shown raw.
- Prove actions and tool calls with their targets and results are visible, in order.
- Prove a file change is shown as a diff and confirmed or rejected inside the session, in both outcomes.
- Prove the gate is not vacuous by reporting a line-based control session red.
- Keep every previously declared check of the repository at its previous result.
- Leave the engine's command surface and the client's non-interactive behaviour untouched.

## Non-Goals

- Changing the client's behaviour or fixing client-side defects; the gate reports a regression, the client's own work owns the fix.
- Changing the engine's parameterized command surface or its machine-readable contract with the client.
- Replacing or relaxing the existing self-hosting check or the existing contract check between the engine and the client.
- Adding or keeping any automated check that reads a documentation file.
- Comparing screens pixel by pixel with another product, or reproducing another product's exact wording and layout.
- Behaviour outside the named set: themes, configurable key bindings, plugins, release readiness, performance benchmarking.
- Publishing, tagging, releasing or deploying anything, or depending on an artifact that does not exist yet.
- Making the scenario meaningful in environments that have no interactive terminal.

## User Decisions

| ID | Decision | Source |
|----|----------|--------|
| — | D-001: The interactive client lives in a separate public repository in the same organization as the engine. | User decision log, 2026-11-16 21:14 |
| — | D-002: The client is a thin user interface over the engine's parameterized commands; it does not call the model, read project files or run checks itself, and model access, the sandbox, independent QA, review and release approval stay in the engine. | User decision log, 2026-11-16 18:31 |
| — | D-003: The base parameterized command line stays in the engine; the separate client replaces the interactive chat mode. | User decision log, 2026-11-16 18:31 |
| — | D-004: The client's working name is Forgel Code, it is installed as a command-line client, follows a Pareto 20/80 scope and imports nothing from the engine. | User decision log, accepted 2026-11-16 18:34 |
| — | D-005: The client repository is public and lives in the same organization as the engine repository. | User decision log, 2026-11-16 21:14 |
| — | D-007: The one free-text engine entry point is the free-form say operation, every client-facing operation is a parameterized command answering with an optional single machine-readable object, and the active project is an engine-side session with the default key local. | User decision log, accepted 2026-11-16 18:34 |

## Functional Requirements

- **FR-1**: The program-level verification declared for this repository includes a check that drives the interactive terminal client in a real terminal session: key-level input is delivered to the session and the text the terminal displays is read, instead of feeding request lines and capturing the process output.
- **FR-2**: The verdict of that check is taken from the observed terminal session: it is green only when every behaviour the check covers was observed in that session, and red otherwise.
- **FR-3**: The same check reports red for a control session that behaves as a line-based wrapper, so a green verdict cannot come from a check that observes nothing.
- **FR-4**: The check runs unattended, goes to no outside service for its answers, and repeats its verdict unchanged on unchanged behaviour.
- **FR-5**: The check sends arrow-key cursor movement and text-editing input and requires the text that is finally submitted to be the edited text; when the input cannot be edited that way the check is red.
- **FR-6**: The check submits several requests in one session, recalls an earlier request through input history, requires the recalled text to be shown, and requires it to be submittable again; when history is unavailable the check is red.
- **FR-7**: The check submits a multi-line request and, in one submission, a pasted block of several thousand characters, and requires the request to reach the agent unaltered; text that is truncated or dropped makes the check red.
- **FR-8**: The check requires the answer to become visible in the terminal while it is still being produced, so that a single rendering of a finished answer does not satisfy it.
- **FR-9**: The check requires an answer containing a heading, a list, emphasis, inline code, a fenced code block, a table and a quote to be displayed as marked-up text, distinguishable from the raw characters of the same answer.
- **FR-10**: The check requires every action and tool call performed during the answer to be visible in the session with its target and its result, in the order in which it happened.
- **FR-11**: The check requires a file-changing action to be presented as a diff in which added and removed content are distinguishable before the change is applied.
- **FR-12**: The check answers the in-session confirmation of a file-changing action both ways across the scenario: an accepted change is applied and a rejected change is not applied, and the diff shown before each answer matches the change that follows it.
- **FR-13**: When the verdict is red, the check names which behaviour was not observed, and the program-level verification of this repository then reports a non-zero result.
- **FR-14**: Every check this repository declared before this task keeps its previous result, including the self-hosting check and the contract check between the engine and the client, and the client's non-interactive behaviour is unchanged.
- **FR-15**: The scenario ends unattended within the time the program-level verification allows and leaves no stray processes, open sessions or temporary working state behind.

## User Stories

- As the project owner, I want the engine's own verification to drive the interactive client through a real terminal session, so that a console wrapper cannot be accepted as an interactive agent environment.
- As the project owner, I want a red verdict to name what was not observed, so that a regression tells me which behaviour broke instead of only that something failed.
- As the project owner, I want a line-based control session to be reported red, so that I know a green verdict means the session was really observed.
- As the project owner, I want keyboard editing, history and a large pasted request exercised inside one session, so that input handling is proven rather than assumed.
- As the project owner, I want the progressive answer, the markup, the tool calls and the diff confirmation exercised in the same run, so that the whole interactive experience is gated at once.
- As a later developer, I want the previously declared checks of this repository to keep their results, so that the new gate cannot quietly replace or weaken what was already proven.

## Acceptance Criteria

- **AC-1**: AC-1: The declared program-level verification reports a check that drove the interactive terminal client inside a real terminal session and took its verdict from the key-level input sent and the terminal text read. Judged by the declared program-level verification and by review of the recorded session, which must show a terminal session was driven rather than lines piped in.
- **AC-2**: AC-2: That check is green only when all behaviours it covers were observed in the session, and is red when one is missing. Judged by the reported verdict and by review that the covered behaviours are exactly those in this specification.
- **AC-3**: AC-3: The same check reports red for a control session that behaves as a line-based wrapper. Judged by the reported control verdict and by review that a green control is treated as a failure of the gate.
- **AC-4**: AC-4: Repeating the declared program-level verification on unchanged behaviour yields the same verdict, and no run needs an outside service or human input. Judged by comparing the reported verdicts of the runs and by review of whether any run needed outside help.
- **AC-5**: AC-5: Inside one session, arrow-key cursor movement and editing change the text that is finally submitted, and the check is green only when the submitted text equals the edited text. Judged by the reported outcome.
- **AC-6**: AC-6: An earlier request is recalled through input history in the same session, shown, and submitted again; history being unavailable makes the check red. Judged by the reported outcome.
- **AC-7**: AC-7: A multi-line request and a pasted block of several thousand characters submitted at once reach the agent unaltered, and truncation or loss makes the check red. Judged by the reported outcome.
- **AC-8**: AC-8: The answer becomes visible in the terminal while it is still being produced, and a single rendering of the finished answer does not satisfy the check. Judged by the reported outcome and by review of the recorded session, which must show the answer appearing progressively.
- **AC-9**: AC-9: An answer containing a heading, a list, emphasis, inline code, a fenced code block, a table and a quote is displayed as marked-up text and is distinguishable from the raw characters of the same answer. Judged by the reported outcome and by review of the recorded session display.
- **AC-10**: AC-10: Every action and tool call performed during the answer appears in the session with its target and its result, in the order in which it happened. Judged by the reported outcome and by review of the recorded session.
- **AC-11**: AC-11: A file-changing action is displayed as a diff with distinguishable added and removed content before the change is applied. Judged by the reported outcome and by review of the recorded diff display.
- **AC-12**: AC-12: In one scenario the in-session confirmation is accepted and the change is applied, in another it is rejected and the change is not applied, both answers given inside the same session, and the diff shown beforehand matches the resulting change. Judged by the reported outcomes of both scenarios.
- **AC-13**: AC-13: A red verdict names the behaviour that was not observed and makes the repository's program-level verification result non-zero. Judged by the reported verdict and result, and by review that the named behaviour is the one that regressed.
- **AC-14**: AC-14: Every previously declared check of this repository keeps its previous result, including the self-hosting check and the contract check between the engine and the client, and the client's non-interactive behaviour is unchanged. Judged by the reported results of every declared check.
- **AC-15**: AC-15: The scenario completes unattended within the time the program-level verification allows and leaves no stray processes, open sessions or temporary working state. Judged by the completion of the declared verification without intervention and by review that nothing was left running or behind.

## Work Packages

### 1. A gate driven by a real terminal session, not by piped lines
- The program-level verification declared for this repository includes a check that drives the interactive terminal client in a real terminal session: key-level input is delivered to the session and the text the terminal displays is read, instead of feeding request lines and capturing the process output.
- The verdict of that check is taken from the observed terminal session: it is green only when every behaviour the check covers was observed in that session, and red otherwise.
- The same check reports red for a control session that behaves as a line-based wrapper, so a green verdict cannot come from a check that observes nothing.
- AC-1: The declared program-level verification reports a check that drove the interactive terminal client inside a real terminal session and took its verdict from the key-level input sent and the terminal text read. Judged by the declared program-level verification and by review of the recorded session, which must show a terminal session was driven rather than lines piped in.
- AC-2: That check is green only when all behaviours it covers were observed in the session, and is red when one is missing. Judged by the reported verdict and by review that the covered behaviours are exactly those in this specification.
- AC-3: The same check reports red for a control session that behaves as a line-based wrapper. Judged by the reported control verdict and by review that a green control is treated as a failure of the gate.

### 2. Keyboard editing, input history and large requests
- The check sends arrow-key cursor movement and text-editing input and requires the text that is finally submitted to be the edited text; when the input cannot be edited that way the check is red.
- The check submits several requests in one session, recalls an earlier request through input history, requires the recalled text to be shown, and requires it to be submittable again; when history is unavailable the check is red.
- The check submits a multi-line request and, in one submission, a pasted block of several thousand characters, and requires the request to reach the agent unaltered; text that is truncated or dropped makes the check red.
- AC-5: Inside one session, arrow-key cursor movement and editing change the text that is finally submitted, and the check is green only when the submitted text equals the edited text. Judged by the reported outcome.
- AC-6: An earlier request is recalled through input history in the same session, shown, and submitted again; history being unavailable makes the check red. Judged by the reported outcome.
- AC-7: A multi-line request and a pasted block of several thousand characters submitted at once reach the agent unaltered, and truncation or loss makes the check red. Judged by the reported outcome.

### 3. Answer visible while produced and rendered as markup
- The check requires the answer to become visible in the terminal while it is still being produced, so that a single rendering of a finished answer does not satisfy it.
- The check requires an answer containing a heading, a list, emphasis, inline code, a fenced code block, a table and a quote to be displayed as marked-up text, distinguishable from the raw characters of the same answer.
- AC-8: The answer becomes visible in the terminal while it is still being produced, and a single rendering of the finished answer does not satisfy the check. Judged by the reported outcome and by review of the recorded session, which must show the answer appearing progressively.
- AC-9: An answer containing a heading, a list, emphasis, inline code, a fenced code block, a table and a quote is displayed as marked-up text and is distinguishable from the raw characters of the same answer. Judged by the reported outcome and by review of the recorded session display.

### 4. Visible actions and diffs confirmed inside the session
- The check requires every action and tool call performed during the answer to be visible in the session with its target and its result, in the order in which it happened.
- The check requires a file-changing action to be presented as a diff in which added and removed content are distinguishable before the change is applied.
- The check answers the in-session confirmation of a file-changing action both ways across the scenario: an accepted change is applied and a rejected change is not applied, and the diff shown before each answer matches the change that follows it.
- AC-10: Every action and tool call performed during the answer appears in the session with its target and its result, in the order in which it happened. Judged by the reported outcome and by review of the recorded session.
- AC-11: A file-changing action is displayed as a diff with distinguishable added and removed content before the change is applied. Judged by the reported outcome and by review of the recorded diff display.
- AC-12: In one scenario the in-session confirmation is accepted and the change is applied, in another it is rejected and the change is not applied, both answers given inside the same session, and the diff shown beforehand matches the resulting change. Judged by the reported outcomes of both scenarios.

### 5. Repeatable, honest and unattended verdict
- The check runs unattended, goes to no outside service for its answers, and repeats its verdict unchanged on unchanged behaviour.
- When the verdict is red, the check names which behaviour was not observed, and the program-level verification of this repository then reports a non-zero result.
- Every check this repository declared before this task keeps its previous result, including the self-hosting check and the contract check between the engine and the client, and the client's non-interactive behaviour is unchanged.
- The scenario ends unattended within the time the program-level verification allows and leaves no stray processes, open sessions or temporary working state behind.
- AC-4: Repeating the declared program-level verification on unchanged behaviour yields the same verdict, and no run needs an outside service or human input. Judged by comparing the reported verdicts of the runs and by review of whether any run needed outside help.
- AC-13: A red verdict names the behaviour that was not observed and makes the repository's program-level verification result non-zero. Judged by the reported verdict and result, and by review that the named behaviour is the one that regressed.
- AC-14: Every previously declared check of this repository keeps its previous result, including the self-hosting check and the contract check between the engine and the client, and the client's non-interactive behaviour is unchanged. Judged by the reported results of every declared check.
- AC-15: The scenario completes unattended within the time the program-level verification allows and leaves no stray processes, open sessions or temporary working state. Judged by the completion of the declared verification without intervention and by review that nothing was left running or behind.

## Scope Boundaries

- A program-level terminal-driven scenario added to this repository's verification, driving the interactive client as a separate program inside a real terminal session.
- Reading what the terminal displays and delivering key-level input, with the verdict taken from the observed session.
- Coverage of keyboard editing, input history, multiline entry and large pasted input.
- Coverage of an answer visible while it is being produced and of marked-up rendering of that answer.
- Coverage of visible actions and tool calls with target, result and order.
- Coverage of a file change shown as a diff and confirmed and rejected inside the session, in both outcomes.
- A control session behaving like a line-based wrapper that the same check must report red.
- A red verdict that names the behaviour which was not observed.
- Keeping every previously declared check of this repository at its previous result.
- Changing the client's behaviour or fixing client-side defects; the gate reports a regression, the client's own work owns the fix.
- Changing the engine's parameterized command surface or its machine-readable contract with the client.
- Replacing or relaxing the existing self-hosting check or the existing contract check between the engine and the client.
- Adding or keeping any automated check that reads a documentation file.
- Comparing screens pixel by pixel with another product, or reproducing another product's exact wording and layout.
- Behaviour outside the named set: themes, configurable key bindings, plugins, release readiness, performance benchmarking.
- Publishing, tagging, releasing or deploying anything, or depending on an artifact that does not exist yet.
- Making the scenario meaningful in environments that have no interactive terminal.

## Risks

- The interactive behaviours live in the client; if any of them is not yet delivered, the new gate is red and the task cannot be accepted even though the engine-side work is complete. A red verdict is then the gate doing its job, not a defect of this task.
- Timing sensitivity: input delivered while a session is live races the session's own rendering, so a poorly bounded gate can go red for correct behaviour and make the verification flaky.
- Progressive display is easy to satisfy accidentally when an answer becomes visible quickly; a gate that only sees a final screen would let a line-based wrapper pass.
- A verdict tied to exact screen positions, widths or characters breaks on a different terminal size or language and produces noise instead of a signal.
- A terminal session can behave differently in an unattended verification environment than on a developer's machine, producing a red gate about the environment rather than the product.
- Confirmation is only reachable if the client's confirmation is driven from inside the session; a confirmation that expects input from outside leaves the scenario waiting until its time runs out.
- An unbounded wait on a session that never answers can stall the declared verification and block every later work item in the project.
- The control session can drift into being a near-copy of the real client, at which point a red control no longer proves the gate observes anything real.
- The interactive client may be missing from the verification environment; the gate must then fail with the reason stated rather than appear green.

## Open Questions

- None.

## Assumptions

- The interactive terminal client is present wherever the program-level verification runs; this task owns the engine side of the pair, not the client's behaviour.
- The interactive behaviours named here are delivered by the client's own work; until they are, a red verdict is the gate working correctly.
- The engine already makes an answer observable while it is being produced, so progressive display can be asserted from the terminal.
- Marked-up text means headings, lists, emphasis, inline code, fenced code blocks, tables and quotes — the markup the agent commonly produces.
- A pasted block means several thousand characters submitted as one request.
- The in-session confirmation of a file change can be answered inside the terminal session itself.
- The control session that must be reported red is produced inside this repository's own verification material, not by the client.
- Differences in terminal size, language and font must not change the verdict; verdicts rest on behaviours, not on exact screen layout.
- Environments without an interactive terminal are out of scope for this gate.

## Related Documents

- PLAN.md
- AGENTS.md
- FORGEL.md
- docs/program/decisions.md
- docs/program/state.md
- docs/engine-behaviour.md

## Revision History

- 1.0.0 — initial specification of a terminal-driven program-level gate in the engine repository.
- 1.1.0 — respec: requirements, acceptance, constraints, goals, user stories, risks and assumptions restated as observable behaviour only with no implementation detail, the acceptance criteria and requirements grouped into five cohesive work packages of at most four acceptance criteria each.
- 1.2.0 — respec fix: every work package carries an explicit title, the unattended and offline nature of the run is stated as behaviour rather than as an environment or tool, and the packages are rebalanced so each index appears once.
