# Task Spec: Take owner messages up at the step boundary of every agent, deterministically

## Document Information

| Field | Value |
|-------|-------|
| Feature | Take owner messages up at the step boundary of every agent, deterministically |
| Project | — |
| Task | `20270101171659_take-owner-messages-up-at-the-step-bound` |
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

The daemon is meant to take a waiting owner message up between the individual steps of whichever agent is working, but the declared release-session end-to-end run does not hold that for agents other than the coding agent, and the same scenarios give different outcomes from one run to another. The owner therefore cannot rely on a message arriving at any moment being answered promptly and truthfully while the work resumes untouched, and the evidence meant to prove it is unstable.

**Outcome:** A waiting owner message is taken up after exactly one completed step of whichever agent is working — one model call, one tool call or one command — at every stage of the work, not only for the coding agent and not only at a handover between agents or stages. The step in progress completes and keeps its effect, the message is answered while the work is suspended, and the work then resumes from the step it reached without repeating a completed step. Repeating the declared release-session scenarios, including in a different order, produces the same outcome, and each scenario runs from fully reset state.

## Product Intent

The owner can steer a running release at any moment and trust that the message is handled at the next completed step of whatever agent is working, that no finished step is repeated or lost, and that the evidence in the declared real runs is stable instead of flapping between runs.

## User Experience

While work is running at any stage, the owner sends a message. It is taken up and answered after the single step in progress finishes — before the working agent takes its next step — and the answer reflects the true state at that moment: the release in progress and its stage, the task in progress and its stage, and which agent is working. The background work is not failed, paused, cancelled, reworked or stopped by the message; it continues from the step it reached, and a completed step's effect appears exactly once. Repeating the same runs, in another order, yields the same result rather than a different one.

## Roadmap

—

## Goals

- A waiting owner message is taken up between individual steps of whichever agent is working, at every stage, not only for the coding agent.
- The completed step keeps its effect, and the work resumes from the step it reached without repeating it.
- The owner's answer during the suspension reports the real release, task, stage and agent.
- The declared release-session scenarios that prove this pass in a real run and give the same outcome on repeated runs, including in a different order.
- Nothing existing is weakened and no new limit or duration budget is introduced.

## Non-Goals

- Changing what the chat agent does with a message once it has been taken up; its routing rules stay as recorded.
- Changing how the client displays messages, questions, progress or answers.
- Introducing any duration or time budget, or any hard limit or retry counter that interrupts the development loop.
- Recording the owner's prohibition of duration and time budgets as a product decision — a separate deliverable records it.
- Cleanup of processes and temporary homes left behind by end-to-end and test runs.
- Adding new user-facing surfaces, commands or capabilities.

## User Decisions

| ID | Decision | Source |
|----|----------|--------|
| — | Any user message is taken up at the next completed step of whatever agent is working — one model call, one tool call or one command — at every stage of every agent, not only between large units such as a handover between agents. | User decision D-157 |
| — | User-message handling lives inside the daemon: a message interrupts any background processing after one completed step for any agent, and the chat agent decides where the request goes. | User decisions D-107, D-120, D-140 |
| — | Chat-agent routing is unchanged: answer a question immediately, respec a task, replan the release, record on the roadmap or hand to work as recorded. | User decision D-108 |
| — | No hard limits or retry counters that interrupt the development loop may be introduced. | User decision D-085 |
| — | Every end-to-end scenario must have a deterministic verifiable outcome and state must be fully reset between scenarios or scenario groups, with a reset cost proportionate to the goal. | User decision D-122 |
| — | The chat agent answers any question about the current state of the work with full correspondence to actual reality, without internal jargon. | User decision D-161 |
| — | The engine may be changed when that is required to achieve the agreed behaviour. | User decisions D-121, D-141, D-162 |

## Functional Requirements

- **FR-1**: A waiting owner message is taken up after the current step of whichever agent is working completes and before its next step, where a step is one model call, one tool call or one command; this holds at every stage of the work — sizing, product description upkeep, planning, requirements writing, planner gates, coding, quality verification, review and its gate, release audit and its gate, release completion and finalization, next-release selection and release train steps — and not only for the coding agent and not only at a handover between agents or stages.
- **FR-2**: The step in progress always completes and keeps its effect, and taking up the owner message never fails, pauses, cancels, reworks or stops the background work.
- **FR-3**: The owner message is answered while the interrupted work is suspended and before that work continues, and the answer reflects the true state at that moment — the release in progress and its stage, the task in progress and its stage, and which agent is working — including while the work is still running.
- **FR-4**: Once the message has been handled, the interrupted work resumes from the step it reached without repeating a completed step: an already completed model call, tool call or command is not performed again, its recorded effect appears exactly once, and the work reaches its normal outcome.
- **FR-5**: The outcome of step-boundary uptake is the same on repeated runs and does not depend on the order in which the declared release-session scenarios run, on state left behind by earlier scenarios, or on a race between the moment the message arrives and the step boundary.
- **FR-6**: Every declared scenario used to prove this starts from fully reset state and has an outcome that is deterministic and reliably verifiable; where an outcome cannot be verified reliably the criterion is changed to one that can be, and only when that is impossible is the scenario removed with recorded justification.
- **FR-7**: No existing check or scenario is removed, skipped or weakened to make these scenarios pass; behaviour already covered elsewhere keeps its checks.
- **FR-8**: No duration or time budget or limit, and no hard limit or retry counter that interrupts the development loop, is introduced anywhere in this change; duration protection remains with the existing mechanism that stops work whose progress has stalled (cited from the owner's replan request, item 3, until the decision recording it lands).

## User Stories

- As the owner, I want my message taken up after the single step in progress of whichever agent is working — not after the whole task and not at the next handover — so that I get an answer promptly at any stage.
- As the owner, I want the answer to tell me the real release, task, stage and agent at that moment, so that I trust what I am told while work runs.
- As the owner, I want the interrupted work to carry on from the step it reached without repeating a finished step, so that nothing is done twice or lost because I spoke.
- As the owner, I want the evidence in the declared real runs to be the same on repeated runs and in any order, so that a passing result means something.

## Acceptance Criteria

- **AC-1**: In the declared real release-session run, at each affected stage the owner message is taken up after the single step in progress and before the next step of the agent that was working — for the coding agent and for the non-coding agents alike — with the uptake and the resumption observable and the stage's own outcome unchanged.
- **AC-2**: The unit coverage of step-boundary uptake exercises every agent role that performs model or tool steps, and passes.
- **AC-3**: The owner answer is produced while the background work is suspended, before it continues, and names the release in progress and its stage, the task in progress and its stage, and the agent that is working, with the work still running at that moment.
- **AC-4**: The interrupted work resumes from the step it reached: completed steps are not repeated, each recorded effect appears exactly once, and the task and the release reach their normal outcome.
- **AC-5**: Running the affected declared release-session scenarios twice, the second time in a different order, yields identical outcomes; no affected scenario passes in one order and fails in another.
- **AC-6**: Each affected scenario runs from fully reset state, and its outcome does not depend on earlier scenarios or on leftover state.
- **AC-7**: No existing check or scenario is removed, skipped or weakened, and the repository unit suite and the affected declared scenarios pass as they stand.
- **AC-8**: The change contains no duration or time budget, and no retry limit or counter that interrupts the development loop.

## Work Packages

### 1. Step-boundary uptake at every stage of every agent
- A waiting owner message is taken up after the current step of whichever agent is working completes and before its next step, where a step is one model call, one tool call or one command; this holds at every stage of the work — sizing, product description upkeep, planning, requirements writing, planner gates, coding, quality verification, review and its gate, release audit and its gate, release completion and finalization, next-release selection and release train steps — and not only for the coding agent and not only at a handover between agents or stages.
- The step in progress always completes and keeps its effect, and taking up the owner message never fails, pauses, cancels, reworks or stops the background work.
- In the declared real release-session run, at each affected stage the owner message is taken up after the single step in progress and before the next step of the agent that was working — for the coding agent and for the non-coding agents alike — with the uptake and the resumption observable and the stage's own outcome unchanged.
- The unit coverage of step-boundary uptake exercises every agent role that performs model or tool steps, and passes.

### 2. The answer given during the suspension reports the true live state
- The owner message is answered while the interrupted work is suspended and before that work continues, and the answer reflects the true state at that moment — the release in progress and its stage, the task in progress and its stage, and which agent is working — including while the work is still running.
- The owner answer is produced while the background work is suspended, before it continues, and names the release in progress and its stage, the task in progress and its stage, and the agent that is working, with the work still running at that moment.

### 3. Resumption from the step reached without repeating a completed step
- Once the message has been handled, the interrupted work resumes from the step it reached without repeating a completed step: an already completed model call, tool call or command is not performed again, its recorded effect appears exactly once, and the work reaches its normal outcome.
- The interrupted work resumes from the step it reached: completed steps are not repeated, each recorded effect appears exactly once, and the task and the release reach their normal outcome.

### 4. Deterministic, order-independent verification from fully reset state
- The outcome of step-boundary uptake is the same on repeated runs and does not depend on the order in which the declared release-session scenarios run, on state left behind by earlier scenarios, or on a race between the moment the message arrives and the step boundary.
- Every declared scenario used to prove this starts from fully reset state and has an outcome that is deterministic and reliably verifiable; where an outcome cannot be verified reliably the criterion is changed to one that can be, and only when that is impossible is the scenario removed with recorded justification.
- Running the affected declared release-session scenarios twice, the second time in a different order, yields identical outcomes; no affected scenario passes in one order and fails in another.
- Each affected scenario runs from fully reset state, and its outcome does not depend on earlier scenarios or on leftover state.

### 5. Nothing existing weakened and no new limit introduced
- No existing check or scenario is removed, skipped or weakened to make these scenarios pass; behaviour already covered elsewhere keeps its checks.
- No duration or time budget or limit, and no hard limit or retry counter that interrupts the development loop, is introduced anywhere in this change; duration protection remains with the existing mechanism that stops work whose progress has stalled (cited from the owner's replan request, item 3, until the decision recording it lands).
- No existing check or scenario is removed, skipped or weakened, and the repository unit suite and the affected declared scenarios pass as they stand.
- The change contains no duration or time budget, and no retry limit or counter that interrupts the development loop.

## End-to-end Scope

—

## Scope Boundaries

- Step-boundary uptake of a waiting owner message at every stage of every agent that performs background work: sizing, product description upkeep, planning, requirements writing, planner gates, coding, quality verification, review and its gate, release audit and its gate, release completion and finalization, next-release selection and release train steps.
- Preserving the completed step and its effect, and resuming the interrupted work from the step it reached without repeating a completed step.
- The answer given while the work is suspended reporting the true live state at the moment of handling.
- Deterministic, order-independent outcomes of the declared release-session scenarios that exercise step-boundary uptake, with full state reset between scenarios or scenario groups.
- Keeping every existing check and scenario intact and introducing no new limit.
- Changing what the chat agent does with a message once it has been taken up; its routing rules stay as recorded.
- Changing how the client displays messages, questions, progress or answers.
- Introducing any duration or time budget, or any hard limit or retry counter that interrupts the development loop.
- Recording the owner's prohibition of duration and time budgets as a product decision — a separate deliverable records it.
- Cleanup of processes and temporary homes left behind by end-to-end and test runs.
- Adding new user-facing surfaces, commands or capabilities.

## Risks

- The owner's prohibition of duration and time budgets is not yet recorded as a product decision; this specification cites it as the owner's replan request item 3 and does not claim the decision is already recorded.
- Agents that build their own model client or perform many internal steps inside one call may still yield only at coarse boundaries; only a real run shows yielding after one single step, not a formal pass.
- A scenario may stay timing-dependent if message arrival races the held step; the criterion then has to become reliably verifiable rather than the race being accepted.
- Reworking the shared step-boundary mechanism risks regressing per-project isolation, request interruption, the waiting behaviour of a second owner message and handover rules, so the existing unit suite must stay green.
- There is a temptation to delete or loosen a check to make a flapping scenario pass; the specification forbids it and verification must confirm nothing was weakened.

## Open Questions

- None.

## Assumptions

- A step is one model call, one tool call or one command an agent performs; internal bookkeeping between steps is not a separate step.
- Every agent role that performs model or tool steps during a release is in scope, including next-release selection and the release train stages, because the recorded rule names every stage of the work.
- The declared release-session scenarios already exist and already assert step-boundary uptake; this task makes them hold for every stage and makes their outcomes stable, without adding a new surface.
- Determinism is expressed by running the affected scenarios repeatedly and in a different order, because the recorded rule requires order independence and full state reset.
- The description of this behaviour already present in the project's process text states the rule; if delivery changes it, the text is judged by reading it.
- Verification of the other work of the current release is unaffected by this task.

## Related Documents

- FORGEL.md
- AGENTS.md
- docs/engine-behaviour.md
- docs/daemon-api.md
- tests/e2e/README.md

## Revision History

- 1.0.0 — initial specification of deterministic step-boundary uptake of owner messages at every stage of every agent.
- 1.1.0 — grouped requirements and acceptance criteria into cohesive work packages of at most four acceptance criteria each, and removed implementation detail from the behavioural fields.
- 1.2.0 — gave every work package a title and removed the remaining process and implementation wording from the behavioural fields.
