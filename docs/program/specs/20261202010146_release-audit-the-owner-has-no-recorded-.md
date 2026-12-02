# Task Spec: Release audit: The owner has no recorded observation that the installed terminal client streams

## Document Information

| Field | Value |
|-------|-------|
| Feature | Release audit: The owner has no recorded observation that the installed terminal client streams |
| Project | — |
| Task | `20261202010146_release-audit-the-owner-has-no-recorded-` |
| Plan | `` |
| Repository | `main` |
| Status | Specification |
| Version | 1.0.0 |
| Created | 2026-12-02T04:34:19+00:00 |
| Source | Plan `` |
| Author | Forgel requirements writer |

## Research

—

## Overview

The release audit could not find any recorded observation that the shipped interactive terminal client, once installed, does the three things the owner's acceptance depends on: shows an answer on screen while it is still being produced, keeps accepting typing and an interrupt during that run, and presents a proposed file change and takes the owner's decision inside the session. Without that observation a regression back to one blocking ask-answer flow would reach the owner unnoticed, which is exactly the outcome the owner's acceptance criteria and risk notes forbid. The engine is the side of the pair that must make those behaviours possible: progressive answer content, an answer that survives interruption, input taken during a run, actions reported as they happen, a change that waits for a decision, a conversation that survives a restart, and failures that do not end the session. If the engine cannot supply them, no screen can.

**Outcome:** The engine demonstrably supports the interactive environment: answer content becomes readable while the answer is still being produced; an answer in progress can be interrupted and keeps its partial content marked as interrupted; a message sent during a run is accepted and handled afterwards in order; each action becomes observable as it happens with what it touched, how it ended and its current state; a proposed file change is shown with distinguishable added and removed content and is not applied until an explicit accept-or-reject decision is recorded and visible in the same session; the conversation survives a restart of the program that drives the engine and continues in the same context; an engine failure leaves the session usable with a stated cause and next action. Automated non-interactive use keeps its previous outcomes, an answer that never becomes readable before completion is reported as a failed request rather than as one completed block, and the engine's other existing non-interactive behaviour is unchanged.

## Product Intent

Forgel Code must be a genuine interactive agent environment over the Forgel engine, behaviourally comparable to the reference product at the 20/80 level, and never again a console wrapper with a single ask-answer flow. The client stays a thin user interface; the engine owns the model, execution, checks, review and release, and keeps its parameterized non-interactive surface for automation. The engine may change in this release where that is required to deliver the environment.

## User Experience

The owner starts the client in a project and stays in one continuous session. A reply appears on screen as it is written while the owner keeps reading, scrolling and typing the next message; the owner can interrupt a reply, and the interrupted reply stays on screen marked as interrupted. Actions appear in the order they happen with what they touched and how they ended. A file the agent proposes to change is shown as a diff and waits for the owner's decision inside the session; nothing changes until the owner decides, and the decision is visible there. Closing and reopening the client brings the earlier conversation back and the next message continues that same conversation. An engine problem is explained in place and the prompt stays alive instead of the session ending.

## Roadmap

—

## Goals

- Give the engine the behaviour the interactive environment depends on: progressive answer content, interruptible answers, input accepted during a run, orderly action reporting.
- Make a proposed file change an in-session decision, shown as a diff and applied only on approval.
- Keep the conversation and its context across a restart of the driving program.
- Keep the session alive and explain failures instead of ending the input flow.
- Preserve automated non-interactive use and the engine's existing behaviour so the pair with the client keeps working.
- Produce bounded evidence that these behaviours hold, closing the audit gap on the engine side.

## Non-Goals

- A pixel-identical reproduction of the reference product's screen; the requirement is behavioural comparability on the agreed core interactions
- A minimal console or a single input-output flow; that outcome fails acceptance
- Moving model access, execution, independent checks, review or release control out of the engine
- Removing or degrading the parameterized non-interactive surface used by automation
- Full feature parity with the reference product beyond the agreed core interaction set
- Rebuilding the engine without need; engine changes are limited to those the environment requires
- The cancelled machine-readable-failures work; it is not part of this milestone
- Assigning a version or publishing a release

## User Decisions

| ID | Decision | Source |
|----|----------|--------|
| — | D-002: The client is a thin user interface over the engine's parameterized commands; model access, execution, independent checks, review and release approval stay in the engine. | User decision log, D-002 (user, 2026-11-16 18:31) |
| — | D-003: The parameterized non-interactive surface stays in the engine; the separate client replaces the interactive chat mode. | User decision log, D-003 (user, 2026-11-16 18:31) |
| — | D-008: Rework Forgel Code into a full interactive agent environment like Claude Code; the console utility with one input-output stream is explicitly rejected. | User decision log, D-008 |
| — | D-009: The original 20/80 requirement means a real slice of Claude Code functionality, not the roughly 1% earlier console iterations delivered. | User decision log, D-009 |
| — | D-010: Non-linear input and output, keyboard handling such as arrow keys, no limit on input length, and Markdown highlighting in replies. | User decision log, D-010 |
| — | D-011: The agent dialog shows tool calls and actions, diffs, Markdown-highlighted replies and context/history, and is not a single-threaded input-output loop. | User decision log, D-011 |
| — | D-012: Forgel Code is a thin user interface over the engine; the parameterized surface remains and the chat mode is what gets replaced. | User decision log, D-012 |
| — | D-015: The invented machine-readable-failures requirement is cancelled; the recorded feature document is the source of truth. | User decision log, D-015 |
| — | D-016: The blocked release must be replanned into ordered, independently verifiable tasks rather than left as one oversized task. | User decision log, D-016 |
| — | D-017: The engine may be changed in this release where that is required to deliver the interactive environment. | User decision log, D-017 |

## Functional Requirements

- **FR-1**: Submitting a free-text request produces answer content that becomes readable before the answer is complete, and a consumer can tell unfinished content from the final content.
- **FR-2**: An answer that is being produced can be interrupted on request; production stops, the partial answer stays available in the session marked as interrupted, and a further request is then accepted.
- **FR-3**: A message sent while an answer is being produced is accepted without loss and handled after that answer completes, in the order the messages were sent.
- **FR-4**: Each action the agent performs during an answer becomes observable while the answer is still in progress, in the order it occurred, with the action's target, its result, and whether it is still running, succeeded or failed.
- **FR-5**: A file change produced by an action is shown as a diff in which added and removed content are distinguishable, and is not applied until an explicit accept-or-reject decision has been recorded; the decision is visible in the same session and the outcome — applied or not applied — matches that decision.
- **FR-6**: The conversation and its context are preserved, so that after the program driving the engine is restarted the earlier exchange is available again and a new message continues that same conversation in that same context.
- **FR-7**: When the engine is unavailable, refuses a request, stops responding, or returns an unusable answer, the session stays usable and the failure is reported with what happened and what the owner should do next.
- **FR-8**: Automated, non-interactive use keeps its previous outcomes and completes a single request without requiring any interactive display or decision.
- **FR-9**: A request whose answer never becomes readable before completion is reported as a failed request, never as one completed block, so the loss of progressive output cannot pass unnoticed.
- **FR-10**: The engine's existing non-interactive behaviour, including how a consumer learns which engine it is talking to, remains available and unchanged.

## User Stories

- As the owner, I want an answer to appear while the agent is still writing it, so that I can follow the work instead of waiting for one blocking block.
- As the owner, I want to interrupt a reply and keep its content marked as interrupted, so that I can redirect the agent without losing what was already produced.
- As the owner, I want to send the next message while a reply is still running, so that I do not have to wait for it to finish.
- As the owner, I want to see each action with what it touched and how it ended, so that I know what the agent is doing, not only what it says.
- As the owner, I want a proposed file change shown as a diff and applied only when I accept it, so that I stay in control of my files.
- As the owner, I want the conversation to come back when I reopen the client, so that I can continue in the same context.
- As the owner, I want an engine problem explained inside the session instead of ending it, so that I keep my place and know what to do.
- As a maintainer of automation driving the engine, I want non-interactive use to behave as before, so that automation keeps working while the interactive environment is added.

## Acceptance Criteria

- **AC-1**: A consumer driving a real answer reads answer content before that answer completes and reads the final answer afterwards, and can distinguish the two.
- **AC-2**: With an answer in progress, an interrupt stops production, the partial answer remains available marked as interrupted, and the next request is served in the same session.
- **AC-3**: Two messages sent while an answer is in progress both survive and are handled after that answer, in the order they were sent.
- **AC-4**: During an answer, every action becomes observable before the answer completes, in occurrence order, each with its target, its result and its running, succeeded or failed state.
- **AC-5**: A proposed file change is shown with added and removed content a reader can tell apart and is identifiable as waiting for a decision.
- **AC-6**: No proposed change is applied while it waits for a decision; a rejection leaves the affected files as they were, an acceptance applies exactly the change that was shown, and the decision appears in the same session.
- **AC-7**: After the driving program is restarted, the earlier exchange is available and a newly sent message continues the same conversation in the earlier context.
- **AC-8**: When the engine is unavailable, refuses, stops responding or returns an unusable answer, the session stays usable and the failure states what happened and the next action.
- **AC-9**: Automated, non-interactive use keeps its previous outcomes and completes a single request without asking for any decision, and existing project behaviour is otherwise unchanged.
- **AC-10**: A request that produces no readable answer content before completion is reported as a failed request and never as a completed single block.

## Work Packages

### 1. Progressive, interruptible answers with input taken during a run
- Submitting a free-text request produces answer content that becomes readable before the answer is complete, and a consumer can tell unfinished content from the final content.
- An answer that is being produced can be interrupted on request; production stops, the partial answer stays available in the session marked as interrupted, and a further request is then accepted.
- A message sent while an answer is being produced is accepted without loss and handled after that answer completes, in the order the messages were sent.
- A request whose answer never becomes readable before completion is reported as a failed request, never as one completed block, so the loss of progressive output cannot pass unnoticed.
- A consumer driving a real answer reads answer content before that answer completes and reads the final answer afterwards, and can distinguish the two.
- With an answer in progress, an interrupt stops production, the partial answer remains available marked as interrupted, and the next request is served in the same session.
- Two messages sent while an answer is in progress both survive and are handled after that answer, in the order they were sent.
- A request that produces no readable answer content before completion is reported as a failed request and never as a completed single block.

### 2. Actions reported as they happen, and file changes decided in the session
- Each action the agent performs during an answer becomes observable while the answer is still in progress, in the order it occurred, with the action's target, its result, and whether it is still running, succeeded or failed.
- A file change produced by an action is shown as a diff in which added and removed content are distinguishable, and is not applied until an explicit accept-or-reject decision has been recorded; the decision is visible in the same session and the outcome — applied or not applied — matches that decision.
- During an answer, every action becomes observable before the answer completes, in occurrence order, each with its target, its result and its running, succeeded or failed state.
- A proposed file change is shown with added and removed content a reader can tell apart and is identifiable as waiting for a decision.
- No proposed change is applied while it waits for a decision; a rejection leaves the affected files as they were, an acceptance applies exactly the change that was shown, and the decision appears in the same session.

### 3. Conversation survives a restart and failures keep the session alive
- The conversation and its context are preserved, so that after the program driving the engine is restarted the earlier exchange is available again and a new message continues that same conversation in that same context.
- When the engine is unavailable, refuses a request, stops responding, or returns an unusable answer, the session stays usable and the failure is reported with what happened and what the owner should do next.
- After the driving program is restarted, the earlier exchange is available and a newly sent message continues the same conversation in the earlier context.
- When the engine is unavailable, refuses, stops responding or returns an unusable answer, the session stays usable and the failure states what happened and the next action.

### 4. Existing non-interactive use and engine behaviour preserved
- Automated, non-interactive use keeps its previous outcomes and completes a single request without requiring any interactive display or decision.
- The engine's existing non-interactive behaviour, including how a consumer learns which engine it is talking to, remains available and unchanged.
- Automated, non-interactive use keeps its previous outcomes and completes a single request without asking for any decision, and existing project behaviour is otherwise unchanged.

## Scope Boundaries

- Engine behaviour required by a progressive, interruptible, non-blocking agent session
- Ordered reporting of agent actions with target, result and state while an answer is in progress
- Presenting a proposed file change as a diff and gating its application on an explicit in-session decision
- Preservation of the conversation across a restart of the program that drives the engine
- Failure reporting that keeps the session usable
- Preserving existing automated, non-interactive use of the engine
- Bounded, reproducible evidence inside this work for each of these behaviours
- A pixel-identical reproduction of the reference product's screen; the requirement is behavioural comparability on the agreed core interactions
- A minimal console or a single input-output flow; that outcome fails acceptance
- Moving model access, execution, independent checks, review or release control out of the engine
- Removing or degrading the parameterized non-interactive surface used by automation
- Full feature parity with the reference product beyond the agreed core interaction set
- Rebuilding the engine without need; engine changes are limited to those the environment requires
- The cancelled machine-readable-failures work; it is not part of this milestone
- Assigning a version or publishing a release

## Risks

- The finding is about the client screen the owner actually runs; this work can only prove the engine half, so the client half must be observed in its own work or the finding reopens.
- Making answer content readable before completion can change what automated consumers see; if previous single-response outcomes are not preserved, existing automation breaks.
- Interrupting an answer inside a running execution can leave work half-applied; retaining and marking that answer must not read as a successful completion.
- Gating a change on an explicit decision can duplicate or conflict with a confirmation the engine already asks for, leaving the owner with two unclear decisions.
- Long answers, many actions and large pasted input can degrade the session until progressive output and interruption no longer help.
- If engine failures end the session instead of being reported, the owner loses what was typed, and the interactive promise fails exactly when it matters most.
- Previous attempts at this feature looped without a result; if the work grows beyond small verifiable steps it can be blocked the same way.
- Evidence for live behaviour is easy to turn into an unbounded review of a large change, the failure mode that previously stopped acceptance.

## Open Questions

- None.

## Assumptions

- The agreed core interaction set is the one recorded in the request's user experience: live dialog, real keyboard input, visible actions, diffs with in-session decisions, marked-up replies, persisted context, and failures that keep the session alive. No further owner input is needed for the slice.
- The boundary for permitted engine changes is already decided: changes are allowed where the environment requires them. No further owner input is needed.
- How live behaviour is judged is settled here: the engine-side behaviours are observed through the real engine behaviour in this work, and review is used only for the readability of a shown diff. An open-ended inspection of a large change is not acceptable evidence.
- Features beyond the core interaction set — additional interactive commands, permission modes, sub-agents, external tool integrations, mouse control — are deferred, because the non-goals fix the milestone at the agreed slice.
- The combined installation of the two programs is already released, so it is not a prerequisite of this task.
- The engine today delivers an answer as one completed block; the absence of progressive output is a real gap in the engine and not only in the client screen.
- An interrupted answer is retained and marked as interrupted, and a message sent during a run is handled right after that run without loss; this was decided in the conversation and the owner did not object.
- Whether the whole product reads as an environment comparable to the reference product is judged in the client's own work; this task proves the engine half.

## Related Documents

- docs/program/requests/20261130185610451844_forgel-code-interactive-agent-environment-with-claude-code-l.md
- docs/program/decisions.md
- docs/program/state.md
- PLAN.md

## Revision History

- 1.0.0 — initial specification for the release-audit finding on the engine side of the interactive environment.
- 1.0.1 — split the single work package into four cohesive packages of at most four acceptance criteria each with integer indices; removed implementation detail from requirements, acceptance, constraints, goals, user stories, risks and assumptions.
- 1.0.2 — gave every work package an explicit title; acceptance states observable outcomes only, with no automated check or test command.
- 1.0.3 — removed the remaining implementation detail from constraints, scope, assumptions and risks: no commit, tag, change-set or publication step is named; the language rule now states project artifacts generally.
