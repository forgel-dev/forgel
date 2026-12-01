# Task Spec: Drive an interactive session in the cross-repository end-to-end gate

## Document Information

| Field | Value |
|-------|-------|
| Feature | Drive an interactive session in the cross-repository end-to-end gate |
| Project | — |
| Task | `20261201103656_drive-an-interactive-session-in-the-cros` |
| Plan | `20261201100841_forgel-code-interactive-agent-environmen` |
| Repository | `main` |
| Status | Specification |
| Version | 1.0.0 |
| Created | 2026-12-01T10:36:56+00:00 |
| Source | Plan `20261201100841_forgel-code-interactive-agent-environmen` |
| Author | Forgel requirements writer |

## Research

—

## Overview

The project's own checks prove only that the engine and the terminal client exchange a request and a reply: a session is started, one phrase is sent, one answer is read. Nothing in those checks notices when the answer no longer appears while it is being produced, when the agent's actions and their results are no longer shown in the order they happened, or when a proposed change accepted by the owner inside the session is never applied to the engine's project. An earlier attempt to cover that reporting was written as depending on an outside contract with no usable stand-in, so the work was unbuildable and unverifiable before any code existed. The reporting is this product's own behaviour, produced while it runs, so the gate's own observable results must be the whole requirement, and the redness of each observation must be provable inside this repository.

**Outcome:** The project's own checks drive one real interactive terminal session end to end and report a separate named result for each covered observation: the reply appearing while it is still being produced, the agent's actions shown in order with target and result, a proposed change shown as a diff, and a change applied to the engine's project after the owner accepts it and withheld after the owner rejects it. The check is green only when every observation holds; it is red and names the observation when one is missing, and this redness is demonstrated inside the repository by driving the same session through engine behaviour that legitimately withholds each observation. The checks the project already runs keep running and stay green.

## Product Intent

Forgel Code is a real interactive terminal agent environment over the Forgel engine, measured against Claude Code by the Pareto 20/80 principle (D-008, D-009, D-010, D-011). The project's own check must hold that behaviour, so a regression in live streaming, in action reporting or in confirming a change inside a session turns the project's check red instead of leaving it green.

## User Experience

The owner opens a session and, while the agent is still producing its answer, already reads the beginning of it, sees each action the agent takes with what it acted on and what came back, sees a proposed file change as a readable diff, and confirms or rejects it without leaving the session. From then on, if any of that stops working, the project's own check turns red and names the surface that broke instead of reporting a generic failure or staying quietly green.

## Roadmap

—

## Goals

- Cover the interactive session in the project's own checks instead of by assertions about what a run leaves behind.
- Make a regression in live streaming, in ordered action reporting, or in a change accepted inside the session turn the check red and name the surface.
- Prove that redness inside this repository with negative controls built from the product's own engine behaviour.
- Keep the checks the project already run working alongside the new interactive run.
- Keep the run offline, unattended, bounded, and its evidence small enough to be judged.

## Non-Goals

- A pixel-identical reproduction of any reference product's screen, and any change to how the terminal client draws its interface.
- Work in the client's own repository; this change covers this repository's side of the interactive session only.
- Documentation of the interactive session; that is a separate review-only task.
- Replacing or retiring the checks the project already runs.
- Any dependency on the network, on an outside service or on a human decision during a run.
- Covering interactive surfaces beyond live reply, ordered actions and diff decision in this change.
- Reproducing the behaviour of particular terminal applications beyond the screen text an ordinary terminal session produces.

## User Decisions

| ID | Decision | Source |
|----|----------|--------|
| — | Forgel Code must be a full interactive agent environment like Claude Code; the console utility with one input-output stream is rejected. | D-008 |
| — | The 20/80 requirement means a real slice of Claude Code functionality, not the roughly one percent delivered before. | D-009 |
| — | The client must provide non-linear input and output, keyboard handling, unlimited input length and Markdown highlighting. | D-010 |
| — | The agent dialog must show tool calls and actions, diffs, Markdown-highlighted replies, and context and history, and must not be a single-threaded input-output loop. | D-011 |
| — | Forgel Code is a thin UI client over the engine; the parameterized engine command surface remains and only the chat mode is replaced. | D-012 |
| — | The client is a thin UI over the engine's parameterized commands; model access, the sandbox, independent QA, review and release approval stay in the engine. | D-002 |
| — | The base parameterized command line stays in the engine. | D-003 |
| — | The Forgel engine may be changed in this release if that is required to deliver the Claude Code-level environment. | D-017 |

## Functional Requirements

- **FR-1**: The project's own checks include one interactive end-to-end run that starts a real terminal session against this product's engine, sends one message as typed input, records the owner's decision on a proposed change inside the session, and ends the session normally, unattended and offline.
- **FR-2**: The run records what the session's screen shows over time, so every observation it reports is backed by the recorded screen content of that run rather than by anything the run leaves behind.
- **FR-3**: The run observes the same reply on the session's screen at least twice while it is still being produced, the later observation longer than the earlier one, and reports the live-reply observation as passed only when this happened before the reply was reported complete.
- **FR-4**: For a request on which the agent performs more than one action, the run sees every action in the session in the order performed, each with its target and its result, an action whose result is not yet known being shown as still running, and reports the ordered-actions observation as passed only when the session's order matches the order the engine recorded.
- **FR-5**: When an observation is missing, withheld or contradicted, the run finishes red and names that observation; the observation is never reported as skipped, never reported as passed by inference, and the check never reports itself green in that run.
- **FR-6**: A change the agent proposes is shown in the session as a diff in which added and removed content are distinguishable, and the run reports the diff-shown observation as passed only when the session's diff matches the change the engine proposes.
- **FR-7**: When the owner accepts inside the session the engine's project for that session reflects the accepted change; when the owner rejects, the project stays unchanged and the session remains usable afterwards.
- **FR-8**: The run covers an accepting session and a rejecting session and reports the decision observation as passed only when the two decisions produce opposite outcomes on the engine's project; identical outcomes make the run red and name the decision observation.
- **FR-9**: The check is demonstrated red for the live-reply observation by driving the same session through engine behaviour that supplies the answer only when it is complete, and red for the ordered-actions observation by driving a session in which no action happens for a request that requires one; in each case the run finishes red and names that observation while the rest of the run behaves as usual.
- **FR-10**: The checks the project already run keep running and stay green, and the interactive run is added alongside them rather than replacing any of them.
- **FR-11**: A red run names the failing observation together with the screen content that decided it, so a reader can tell which interactive surface regressed instead of seeing a generic error, and the run stays unattended, offline and bounded in time.

## User Stories

- As the project owner, I want the project's own checks to drive a real interactive session so that a regression in live streaming, in action reporting or in confirming a change turns the check red before I meet it in my terminal.
- As the project owner, I want a red run to name which interactive surface regressed and quote the screen content that decided it, so that I do not have to read the whole change to understand the failure.

## Acceptance Criteria

- **AC-1**: A run of the project's own checks executes the interactive end-to-end session unattended and offline, and the check is green when every observation holds.
- **AC-2**: Every observation the run reports is traceable to screen content recorded during that same run, with none derived from anything the run leaves behind.
- **AC-3**: A normal run reports the live-reply observation as passed with two recorded moments of the same reply, the later one longer, both before completion.
- **AC-4**: A run on which the agent performs more than one action reports the ordered-actions observation as passed, showing each action with its target and result in the order the engine recorded.
- **AC-5**: Driven through the engine behaviour that supplies the answer only when complete, the check finishes red and names the live-reply observation; driven through a session with no action where one was required, the check finishes red and names the ordered-actions observation.
- **AC-6**: In the accepting session the proposed change is shown as a diff with distinguishable added and removed content and the engine's project reflects the accepted change.
- **AC-7**: In the rejecting session the engine's project stays unchanged and the session remains usable afterwards.
- **AC-8**: A run in which accepting and rejecting produce the same outcome on the engine's project finishes red and names the decision observation.
- **AC-9**: The checks the project already run remain in place, keep running and stay green alongside the new interactive run.
- **AC-10**: The interactive run completes with no outside service, no human decision and within the bounded time allowed for one check.
- **AC-11**: A red run names the failing observation and quotes the screen content that decided it, so the regressed surface is identifiable without reading the whole change.

## Work Packages

### 1. One real interactive session inside the project's own checks
- The project's own checks include one interactive end-to-end run that starts a real terminal session against this product's engine, sends one message as typed input, records the owner's decision on a proposed change inside the session, and ends the session normally, unattended and offline.
- The run records what the session's screen shows over time, so every observation it reports is backed by the recorded screen content of that run rather than by anything the run leaves behind.
- A run of the project's own checks executes the interactive end-to-end session unattended and offline, and the check is green when every observation holds.
- Every observation the run reports is traceable to screen content recorded during that same run, with none derived from anything the run leaves behind.

### 2. The reply and the agent's actions observed live and in order
- The run observes the same reply on the session's screen at least twice while it is still being produced, the later observation longer than the earlier one, and reports the live-reply observation as passed only when this happened before the reply was reported complete.
- For a request on which the agent performs more than one action, the run sees every action in the session in the order performed, each with its target and its result, an action whose result is not yet known being shown as still running, and reports the ordered-actions observation as passed only when the session's order matches the order the engine recorded.
- When an observation is missing, withheld or contradicted, the run finishes red and names that observation; the observation is never reported as skipped, never reported as passed by inference, and the check never reports itself green in that run.
- A normal run reports the live-reply observation as passed with two recorded moments of the same reply, the later one longer, both before completion.
- A run on which the agent performs more than one action reports the ordered-actions observation as passed, showing each action with its target and result in the order the engine recorded.
- Driven through the engine behaviour that supplies the answer only when complete, the check finishes red and names the live-reply observation; driven through a session with no action where one was required, the check finishes red and names the ordered-actions observation.

### 3. A proposed change shown as a diff and decided inside the session
- A change the agent proposes is shown in the session as a diff in which added and removed content are distinguishable, and the run reports the diff-shown observation as passed only when the session's diff matches the change the engine proposes.
- When the owner accepts inside the session the engine's project for that session reflects the accepted change; when the owner rejects, the project stays unchanged and the session remains usable afterwards.
- The run covers an accepting session and a rejecting session and reports the decision observation as passed only when the two decisions produce opposite outcomes on the engine's project; identical outcomes make the run red and name the decision observation.
- In the accepting session the proposed change is shown as a diff with distinguishable added and removed content and the engine's project reflects the accepted change.
- In the rejecting session the engine's project stays unchanged and the session remains usable afterwards.
- A run in which accepting and rejecting produce the same outcome on the engine's project finishes red and names the decision observation.

### 4. Redness proven, existing checks kept green, failures readable
- The check is demonstrated red for the live-reply observation by driving the same session through engine behaviour that supplies the answer only when it is complete, and red for the ordered-actions observation by driving a session in which no action happens for a request that requires one; in each case the run finishes red and names that observation while the rest of the run behaves as usual.
- The checks the project already run keep running and stay green, and the interactive run is added alongside them rather than replacing any of them.
- A red run names the failing observation together with the screen content that decided it, so a reader can tell which interactive surface regressed instead of seeing a generic error, and the run stays unattended, offline and bounded in time.
- The checks the project already run remain in place, keep running and stay green alongside the new interactive run.
- The interactive run completes with no outside service, no human decision and within the bounded time allowed for one check.
- A red run names the failing observation and quotes the screen content that decided it, so the regressed surface is identifiable without reading the whole change.

## Scope Boundaries

- One interactive end-to-end run added to the checks the project already runs, driving a real terminal session against this product's engine.
- The live-reply observation: the beginning of an answer visible on the session's screen before the answer is complete.
- The ordered-actions observation: every action the agent performs shown in the session in the order performed, each with its target and its result.
- The change observation: a proposed file change shown in the session as a diff with distinguishable added and removed content.
- The decision observation: the owner's acceptance inside the session applied by the engine to the session's project, and the owner's rejection leaving the project unchanged and the session usable.
- Independent named results for each observation, and a red run that names the observation when one is missing.
- Negative controls inside this repository that drive the same session through engine behaviour withholding live streaming or withholding agent actions, and that make the run red.
- Keeping the checks the project already runs in place, running and green alongside the new interactive run.
- A pixel-identical reproduction of any reference product's screen, and any change to how the terminal client draws its interface.
- Work in the client's own repository; this change covers this repository's side of the interactive session only.
- Documentation of the interactive session; that is a separate review-only task.
- Replacing or retiring the checks the project already runs.
- Any dependency on the network, on an outside service or on a human decision during a run.
- Covering interactive surfaces beyond live reply, ordered actions and diff decision in this change.
- Reproducing the behaviour of particular terminal applications beyond the screen text an ordinary terminal session produces.

## Risks

- The central risk is repeating the earlier block by describing the session's work reporting as an outside contract with no usable stand-in; the requirement therefore stays entirely on what this product's engine shows while it runs.
- Reading a live terminal screen deterministically is the hard part; a run that reads the screen only after the answer completes makes the live-reply observation vacuous or flaky.
- The deterministic offline answer may not naturally contain several actions or a proposed change, so the ordered-actions and diff observations could quietly shrink to one action or a placeholder and weaken the check without turning red.
- A regression in the client cannot be repaired inside this repository, so the run may go red for behaviour this change cannot fix; it must still name the surface honestly instead of adapting to it.
- The run can become slow or uncertain, and a small, concrete report is required so that judgement never depends on inspecting the whole change.
- Accepting and rejecting must produce genuinely opposite outcomes on the engine's project, or the decision observation could pass on identical outcomes.
- Many actions, large diffs or long answers can make the recorded screen content unwieldy and carry the run beyond its bounded time.
- Adding live reporting to a session must not break scripts that send one request and read one reply (D-003), or the change reaches beyond this task.

## Open Questions

- None.

## Assumptions

- The interactive client and the engine remain an installed pair, and the run drives the session the same way an owner's terminal does.
- The product can already answer deterministically and offline for its own checks, so that answer is used as the engine's behaviour for the covered session rather than a stand-in engine.
- The engine has, or can be given, both behaviour that reports its work while it happens and behaviour that answers only when complete; both are this product's own behaviour.
- Where an observation cannot be produced from the deterministic offline answer, the request is adjusted rather than the observation being weakened.
- One session per terminal, so the run drives one session and repeats it with different decisions instead of running sessions side by side.
- Only the three named interactive surfaces are covered here; further surfaces are covered in later work.
- Cohesion is expressed by the ordered packages, which partition both lists with no requirement or criterion left out.

## Related Documents

- docs/program/decisions.md
- docs/program/state.md
- AGENTS.md
- FORGEL.md

## Revision History

- 1.0.0 — initial specification for the end-to-end gate over the interactive session.
- 2.0.0 — respecified after the planner's block: the declaration of the agent's work reporting as an outside dependency with no retrievable contract and no usable stand-in is removed; the requirement is now the product's own observable behaviour in the driven session.
- 2.1.0 — reject-and-rewrite per the respec issue: the rejected outside-contract option is gone from every list, requirements and acceptance stay consistent, and both lists are partitioned into four cohesive packages with whole-number indices covering every index exactly once.
- 2.2.0 — every work package carries an explicit title; package indices remain whole numbers and each package holds at most four acceptance criteria.
- 2.3.0 — removed the wording a reviewer read as an implementation step from risks, and reworded the remaining lists to describe behaviour only: observations are backed by recorded screen content rather than by what a run leaves behind, the existing checks stay in place, and the only outside conditions named are the network, an outside service and a human decision.
