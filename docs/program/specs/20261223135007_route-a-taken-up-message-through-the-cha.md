# Task Spec: Route a taken-up message through the chat agent with the live work state

## Document Information

| Field | Value |
|-------|-------|
| Feature | Route a taken-up message through the chat agent with the live work state |
| Project | — |
| Task | `20261223135007_route-a-taken-up-message-through-the-cha` |
| Plan | `20261223132519_all-user-message-handlers-live-inside-th` |
| Repository | `main` |
| Status | Specification |
| Version | 1.0.0 |
| Created | 2026-12-23T13:50:07+00:00 |
| Source | Plan `20261223132519_all-user-message-handlers-live-inside-th` |
| Author | Forgel requirements writer |

## Research

—

## Overview

A user message that arrives while Forgel is working must not be lost and must not wait for the whole task to end. Once the daemon takes such a message up between two steps of the running work, the chat agent must handle it with a true picture of where the work stands — the roadmap, the current release and its stage, the current task and its stage, and how control passes between agents — so that it can answer a question directly and decide which operation the request needs, while the interrupted work waits instead of stopping or restarting.

**Outcome:** When a user message is taken up mid-work, control of the daemon's work passes to the chat agent and stays with it until it has finished handling the message; meanwhile the background work of whichever agent was running performs no further step and is not aborted. The chat agent handling the message receives the live work state of the project read at that moment, answers questions directly from it, and decides the operation a non-question request needs. After the handling is over the suspended work continues from the step it had reached and the task in progress completes. The repository's unit suite proves the direct answer from the live state and the suspension of the background work until the chat agent is done, and the already declared end-to-end scenario that covers a message taken up at a step boundary is exercised and passes, with no existing test weakened.

## Product Intent

Forgel's chat agent is the single place where the owner's mid-work message is understood: it reads the live state of the running work and answers from it, decides the operation the request needs, and lets the running work wait at the step boundary rather than being aborted or restarted.

## User Experience

While a release or a task is running, the owner sends a message and receives the chat agent's answer or the result of the operation it decided, without waiting for the task to finish and without the task being lost. The answer describes the work as it actually stands at that moment — the current release and its stage, the current task and its stage, the later releases on the roadmap, and the order in which control passes between agents. Once the chat agent has finished handling the message, the interrupted work continues from the step it had reached.

## Roadmap

—

## Goals

- A user message taken up mid-work is handled by the chat agent with the live work state of that moment, while the background work of any agent stays suspended until the chat agent has finished and then resumes from the step it reached.
- The chat agent answers questions directly from the live work state and decides the operation a non-question request needs.
- The repository's unit suite and the declared end-to-end scenario that covers a message taken up at a step boundary both prove the direct answer from the live state and the suspension of the background work until the chat agent is done, without weakening existing coverage.

## Non-Goals

- The routing outcomes themselves — task respecification, replanning of the current release, and recording an unrelated request on the roadmap versus starting it immediately — which other tasks of the same plan deliver.
- The step-boundary interruption mechanism for every agent, which the preceding task of the same plan delivers.
- Adding a new named end-to-end scenario or running the whole declared end-to-end set in this task; only the already declared scenario that covers a message taken up at a step boundary is exercised here, and the full set is run once by the release audit.
- Any change to the terminal client or to its repository; the client already sends messages and renders replies.
- Any change to the daemon API contract, its transport, any SDK, or the replacement Telegram bot.
- Any automated check that reads documentation; documentation correctness is established by review of its text.
- Hard limits or repeat counters that interrupt the development cycle.

## User Decisions

| ID | Decision | Source |
|----|----------|--------|
| — | D-059: The chat agent has access to the roadmap as an operative working tool. | Recorded user decision D-059 (owner message, roadmap request item 1). |
| — | D-060: At any moment during a release the owner can ask for the current status and request any changes. | Recorded user decision D-060 (owner message, item 2). |
| — | D-062: The chat agent has access to the roadmap, the current release and its current stage, the current task and its stage, and the runtime's control flow, and answers any question about them. | Recorded user decision D-062 (owner message, item 2). |
| — | D-063: The chat agent determines the action a request needs and can call it directly or hand control to another agent. | Recorded user decision D-063 (owner message, item 2). |
| — | D-064: While work runs the owner may ask for actions related or unrelated to the current release: add or remove functionality, cancel or change a task, add to or correct their own requirements, stop the work on a release, and add to or change the plans for later releases. | Recorded user decision D-064 (owner message, item 2). |
| — | D-065: The chat agent can cancel a task, change a task's requirements, replan a release with new requirements, stop the work on a release and update the roadmap. | Recorded user decision D-065 (owner message, item 2). |
| — | D-107: User message handling lives inside the daemon; a user message interrupts any background processing after the completion of one current step (a model call, a tool call) for any agent and not only the coding agent, finishing one step and not the whole task, then handing control to the chat agent until it finishes handling the message. | Recorded user decision D-107 (owner message, item 2). |
| — | D-108: The chat agent decides where to route the message: answer a question; respec a task whose requirements changed; replan the release for a change to the current release; record an unrelated request on the roadmap while a release has work in progress or hand it to work immediately when there is no current release. | Recorded user decision D-108 (owner message, item 2). |
| — | D-109: All other commands that go through the command-line interface live in one thread inside the daemon; all direct processing happens inside the daemon's main loop and the command interface only forwards the call. | Recorded user decision D-109 (owner message, item 3). |
| — | D-120: User messages and all commands are processed inside the daemon's single main loop; the command-line interface only forwards the call; a user message preempts background work after one completed step for any agent, and the chat agent decides where to route the request. | Recorded user decision D-120 (earlier owner message recorded in the decision log). |
| — | D-122: The end-to-end rules (deterministic, verifiable scenario outcome; full state reset between scenarios or related groups with a reset cost proportionate to the goal) bind plans, specifications, acceptance criteria, implementation, verification, review and release audit. | Recorded user decision D-122 (owner message introducing the binding e2e rules). |
| — | D-123: Automated tests that read documentation files are forbidden; documentation correctness is established by review of the text. | Recorded user decision D-123 (owner messages on the rule prohibiting documentation tests). |

## Functional Requirements

- **FR-1**: Control passes to the chat agent: when a user message is taken up while background work is running, control of the daemon's work passes to the chat agent and stays with it until the chat agent has finished handling the message; the background work of whichever agent was running stays suspended for that whole time and is neither aborted nor restarted.
- **FR-2**: Nothing advances while the chat agent handles the message: while the chat agent is still handling a taken-up message, no suspended agent performs another step — no model call, no tool action and no change of the project's work records happens from the background work.
- **FR-3**: The suspended work resumes from the step it reached: after the chat agent finishes handling the message, the suspended work continues from the step it had reached, so the task that was in progress finishes with its own recorded steps and result.
- **FR-4**: Messages are handled one at a time in arrival order: a further user message that arrives while the chat agent is handling a message waits until that handling has finished and is then handled in arrival order, each message receiving its own answer, none lost and none merged.
- **FR-5**: The chat agent receives the live work state: when it handles a taken-up message it is given the live work state of the project read at the moment of that handling — the roadmap of later releases, the current release and its stage, the current task and its stage, and the runtime control flow with the process stages in order, their owners, and the current and next stage.
- **FR-6**: The live work state is read afresh for every handled message, so a change of the roadmap, the release, its stage, the task or its stage that occurred since an earlier message is what the next answer is built from.
- **FR-7**: Absence in the live work state is stated plainly: when the live work state records no release, no task, no roadmap or no work in progress, it says so, and an answer built from it names no release, stage, task or roadmap item the state does not show.
- **FR-8**: Questions are answered directly and without side effects: a question taken up mid-work is answered directly by the chat agent from the live work state, the answer is returned to the sender of the message, and answering changes neither the release, the task, the roadmap nor the running work.
- **FR-9**: The chat agent decides the operation: for a message that is not a question, the chat agent decides from the live work state and the runtime control flow which operation the request needs — including that it needs none — and the daemon carries out the operation the chat agent decided, directly or through the agent that owns that work, instead of a fixed local rule, while the background work stays suspended until the chat agent has finished handling the message.
- **FR-10**: Unit coverage exists: the repository's unit tests cover that a message taken up mid-work is answered directly by the chat agent from the live work state of that moment, and that the background work of the interrupted agent stays suspended until the chat agent has finished and then resumes from the step it reached.
- **FR-11**: No regression: no existing test is removed, skipped or weakened, and the existing unit coverage of step-boundary interruption, message ordering and live work state keeps passing unchanged.
- **FR-12**: The declared end-to-end scenario that covers a message taken up at a step boundary shows the owner's messages arriving while a task runs being taken up after the step in progress and answered from the roadmap, the current release and its stage, the current task and its stage and the control flow before the next step of the suspended work, with the task then resuming from the step it reached and completing.

## User Stories

- As the owner, I want to ask where the work stands while a task is running and get an answer built from the live state, so that I do not have to wait for the task to end or ask again later.
- As the owner, I want a message I send mid-work to be taken up after the current step without stopping the task, so that the work continues from where it was while my request is dealt with.
- As the owner, I want the chat agent to work out from the live state what my request needs, so that a question is answered directly and a change request reaches the right operation.

## Acceptance Criteria

- **AC-1**: With background work running and a user message taken up mid-work, the recorded sequence of agents asked for a model answer shows the chat agent handling the message between two consecutive steps of the suspended agent, and the suspended agent answers again only after the chat agent has finished (judged by the repository's test gate).
- **AC-2**: While the chat agent is held in the middle of handling a message, the suspended work performs no further step and the project's work records do not change; once released, the work continues from the step after the one it completed (judged by the repository's test gate).
- **AC-3**: Two messages arriving while the chat agent handles the first are both answered, in arrival order, with distinct answers, and the background work continues only after both have been handled (judged by the repository's test gate).
- **AC-4**: The task in progress when the message was taken up ends completed with its own recorded steps and the artefact of its work, without being restarted or aborted (judged by the repository's test gate).
- **AC-5**: The chat agent's context for a message taken up mid-work contains the later releases of the roadmap, the current release and its stage, the current task and its stage, and the control flow with the stages in order, their owners and the current and next stage, all as they stand at the moment of that handling (judged by the repository's test gate).
- **AC-6**: After the roadmap, the release or the task state changes, the next handled message is answered from the changed state and no longer from the previous one (judged by the repository's test gate).
- **AC-7**: With no release, no task, no roadmap or no work in progress recorded, the live work state states the absence plainly and names no unrecorded release, stage, task or roadmap item (judged by the repository's test gate).
- **AC-8**: A question taken up mid-work is answered directly from the live work state, the answer reaches the sender of the message, and the release, task and roadmap records are unchanged afterwards (judged by the repository's test gate).
- **AC-9**: A non-question message taken up mid-work results in exactly the operation the chat agent decided from the live work state and control flow and in nothing else, while the running work stays suspended until that handling is over (judged by the repository's test gate).
- **AC-10**: The repository's unit suite passes and contains tests that prove the direct answer built from the live work state at the moment of handling and the suspension of the background work until the chat agent has finished (judged by the repository's test gate).
- **AC-11**: Review confirms that no pre-existing test was removed, skipped or relaxed and that the existing coverage of step-boundary interruption, message ordering and live work state is intact (judged by review).
- **AC-12**: The declared end-to-end scenario that covers a message taken up at a step boundary passes and shows the owner's messages taken up after the step in progress, answered from the roadmap, the current release, the current task and the control flow, with the suspended task resuming from the step it reached and completing (judged by the declared end-to-end run of that scenario only).

## Work Packages

### 1. Control passes to the chat agent and the background work waits
- Control passes to the chat agent: when a user message is taken up while background work is running, control of the daemon's work passes to the chat agent and stays with it until the chat agent has finished handling the message; the background work of whichever agent was running stays suspended for that whole time and is neither aborted nor restarted.
- Nothing advances while the chat agent handles the message: while the chat agent is still handling a taken-up message, no suspended agent performs another step — no model call, no tool action and no change of the project's work records happens from the background work.
- The suspended work resumes from the step it reached: after the chat agent finishes handling the message, the suspended work continues from the step it had reached, so the task that was in progress finishes with its own recorded steps and result.
- Messages are handled one at a time in arrival order: a further user message that arrives while the chat agent is handling a message waits until that handling has finished and is then handled in arrival order, each message receiving its own answer, none lost and none merged.
- With background work running and a user message taken up mid-work, the recorded sequence of agents asked for a model answer shows the chat agent handling the message between two consecutive steps of the suspended agent, and the suspended agent answers again only after the chat agent has finished (judged by the repository's test gate).
- While the chat agent is held in the middle of handling a message, the suspended work performs no further step and the project's work records do not change; once released, the work continues from the step after the one it completed (judged by the repository's test gate).
- Two messages arriving while the chat agent handles the first are both answered, in arrival order, with distinct answers, and the background work continues only after both have been handled (judged by the repository's test gate).
- The task in progress when the message was taken up ends completed with its own recorded steps and the artefact of its work, without being restarted or aborted (judged by the repository's test gate).

### 2. The chat agent answers from the live work state
- The chat agent receives the live work state: when it handles a taken-up message it is given the live work state of the project read at the moment of that handling — the roadmap of later releases, the current release and its stage, the current task and its stage, and the runtime control flow with the process stages in order, their owners, and the current and next stage.
- The live work state is read afresh for every handled message, so a change of the roadmap, the release, its stage, the task or its stage that occurred since an earlier message is what the next answer is built from.
- Absence in the live work state is stated plainly: when the live work state records no release, no task, no roadmap or no work in progress, it says so, and an answer built from it names no release, stage, task or roadmap item the state does not show.
- The chat agent's context for a message taken up mid-work contains the later releases of the roadmap, the current release and its stage, the current task and its stage, and the control flow with the stages in order, their owners and the current and next stage, all as they stand at the moment of that handling (judged by the repository's test gate).
- After the roadmap, the release or the task state changes, the next handled message is answered from the changed state and no longer from the previous one (judged by the repository's test gate).
- With no release, no task, no roadmap or no work in progress recorded, the live work state states the absence plainly and names no unrecorded release, stage, task or roadmap item (judged by the repository's test gate).

### 3. The chat agent decides what the request needs
- Questions are answered directly and without side effects: a question taken up mid-work is answered directly by the chat agent from the live work state, the answer is returned to the sender of the message, and answering changes neither the release, the task, the roadmap nor the running work.
- The chat agent decides the operation: for a message that is not a question, the chat agent decides from the live work state and the runtime control flow which operation the request needs — including that it needs none — and the daemon carries out the operation the chat agent decided, directly or through the agent that owns that work, instead of a fixed local rule, while the background work stays suspended until the chat agent has finished handling the message.
- A question taken up mid-work is answered directly from the live work state, the answer reaches the sender of the message, and the release, task and roadmap records are unchanged afterwards (judged by the repository's test gate).
- A non-question message taken up mid-work results in exactly the operation the chat agent decided from the live work state and control flow and in nothing else, while the running work stays suspended until that handling is over (judged by the repository's test gate).

### 4. Proof and no regression
- Unit coverage exists: the repository's unit tests cover that a message taken up mid-work is answered directly by the chat agent from the live work state of that moment, and that the background work of the interrupted agent stays suspended until the chat agent has finished and then resumes from the step it reached.
- No regression: no existing test is removed, skipped or weakened, and the existing unit coverage of step-boundary interruption, message ordering and live work state keeps passing unchanged.
- The declared end-to-end scenario that covers a message taken up at a step boundary shows the owner's messages arriving while a task runs being taken up after the step in progress and answered from the roadmap, the current release and its stage, the current task and its stage and the control flow before the next step of the suspended work, with the task then resuming from the step it reached and completing.
- The repository's unit suite passes and contains tests that prove the direct answer built from the live work state at the moment of handling and the suspension of the background work until the chat agent has finished (judged by the repository's test gate).
- Review confirms that no pre-existing test was removed, skipped or relaxed and that the existing coverage of step-boundary interruption, message ordering and live work state is intact (judged by review).
- The declared end-to-end scenario that covers a message taken up at a step boundary passes and shows the owner's messages taken up after the step in progress, answered from the roadmap, the current release, the current task and the control flow, with the suspended task resuming from the step it reached and completing (judged by the declared end-to-end run of that scenario only).

## End-to-end Scope

—

## Scope Boundaries

- Handing a user message taken up mid-work to the chat agent and keeping the background work of any agent suspended until the chat agent has finished handling it.
- Resuming the suspended work from the step it reached after the chat agent is done, without aborting or restarting the task.
- Giving the chat agent the live work state of the project read at the moment of handling: the roadmap of later releases, the current release and its stage, the current task and its stage, and the runtime control flow.
- The chat agent answering a question directly from that live state and returning the answer to the sender of the message without changing the work.
- The chat agent deciding, from that live state and the control flow, the operation a non-question request needs.
- Unit proof of the direct answer from the live state and of the suspension of background work until the chat agent is done, and proof of the same behaviour through the already declared end-to-end scenario that covers a message taken up at a step boundary, with no existing test weakened.
- The routing outcomes themselves — task respecification, replanning of the current release, and recording an unrelated request on the roadmap versus starting it immediately — which other tasks of the same plan deliver.
- The step-boundary interruption mechanism for every agent, which the preceding task of the same plan delivers.
- Adding a new named end-to-end scenario or running the whole declared end-to-end set in this task; only the already declared scenario that covers a message taken up at a step boundary is exercised here, and the full set is run once by the release audit.
- Any change to the terminal client or to its repository; the client already sends messages and renders replies.
- Any change to the daemon API contract, its transport, any SDK, or the replacement Telegram bot.
- Any automated check that reads documentation; documentation correctness is established by review of its text.
- Hard limits or repeat counters that interrupt the development cycle.

## Risks

- The live work state could be built from the remembered conversation or from a stale snapshot instead of the project's records at the moment of handling, so an answer would describe an earlier state of the release, task or roadmap.
- Suspension could leak: a background step advancing while the chat agent is still handling the message would make the answer and the running work disagree and would let a task result be recorded against a state the chat agent was told is different.
- The three routing branches that follow depend on the chat agent's decision being made from the live state; a weak decision surface here would make those later tasks build on a wrong base.
- This task exercises only the one declared scenario that covers a message taken up at a step boundary; the other owner-message branches are proven by the plan's final task and must not be claimed here.
- The area overlaps with the preceding step-boundary task in the same plan; concurrent edits risk dropping already delivered interruption behaviour or loosening its tests.
- A message arriving while the chat agent handles an earlier message could be nested into the running handling instead of waiting, which would produce interleaved answers and double execution of the same request.
- The declared scenario covers a message taken up during a coding step; a message taken up between steps of another agent role is proven by unit tests here and end-to-end by the scenario of another task in the same plan.

## Open Questions

- None.

## Assumptions

- The step-boundary interruption and resumption for every agent is delivered by the preceding task of the same plan; this task builds on it and does not repeat it.
- The three routing outcomes — respecification of a task, replanning of the current release, and recording an unrelated request on the roadmap versus starting it immediately — are delivered by later tasks of the same plan; here the chat agent's decision from the live state and the direct answer are completed and proven.
- The scenario that covers a message taken up at a step boundary is already declared and already exists; this task extends the behaviour it covers and exercises only that scenario, while the run covering all owner-message branches together stays the plan's final task.
- The existing declaration of stage-appropriate actions for the chat agent is sufficient for it to decide the operation a request needs; this task requires no new operation surface.
- Unit coverage of preemption, message ordering and live work state already exists in the repository and is extended to cover the mid-work taken-up message with the live state, rather than replaced.
- The ordering and resumption guarantees are observed in the unit tests through the recorded sequence of model requests and work records, since the daemon processes the taken-up message on the same execution path as the suspended work.
- The declared end-to-end scenario is deterministic and resets its state, so exercising only that scenario is a reliable proof of the message taken up at the step boundary.

## Related Documents

- PLAN.md
- FORGEL.md
- AGENTS.md
- docs/engine-behaviour.md
- docs/prompts.md
- tests/e2e/README.md

## Revision History

- 1.0.0 — initial specification for the task that routes a taken-up user message through the chat agent with the live work state.
- 1.1.0 — declared the end-to-end run with the single scenario that covers a message taken up at a step boundary, added the requirement and acceptance that this scenario passes with the answer given after the completed step and before the next one, removed the assumption that the task is proven by unit tests only, and narrowed the end-to-end non-goal accordingly.
- 1.2.0 — gave every work package a title, and removed command, file and interface wording from the requirements, acceptance, constraints, goals, user stories, risks and assumptions.
- 1.3.0 — split the requirements and acceptance into one entry per criterion so every work-package index points at a single requirement and a single acceptance criterion.
