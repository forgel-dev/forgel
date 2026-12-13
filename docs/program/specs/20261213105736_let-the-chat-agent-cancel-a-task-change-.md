# Task Spec: Let the chat agent cancel a task, change its requirements, replan the release and stop the release

## Document Information

| Field | Value |
|-------|-------|
| Feature | Let the chat agent cancel a task, change its requirements, replan the release and stop the release |
| Project | — |
| Task | `20261213105736_let-the-chat-agent-cancel-a-task-change-` |
| Plan | `20261213103833_size-a-large-product-request-by-volume-i` |
| Repository | `main` |
| Status | Specification |
| Version | 1.0.0 |
| Created | 2026-12-13T10:57:36+00:00 |
| Source | Plan `20261213103833_size-a-large-product-request-by-volume-i` |
| Author | Forgel requirements writer |

## Research

—

## Overview

While a release runs, the chat agent can answer questions but holds none of the actions the owner actually needs over the running work. A wrong task cannot be dropped, a task's requirements cannot be corrected, an added requirement cannot reach the running release, and a release that has gone the wrong way cannot be stopped; the owner has to wait for the release to end before anything can change, and a message that asks for a change either does nothing or is answered as if it were a status question.

**Outcome:** While a release is running, a free-text owner message that asks to drop a task, change what a task must do, replan the release with an added requirement or stop the release is recognised as that request, is carried out by the chat agent itself or handed to the agent that owns that work, takes effect at the next iteration of the running work without cutting the iteration in progress, and is answered with the action, the work it affected and whether the chat agent did it or handed it on.

## Product Intent

The owner wants the chat agent to be an operative channel over the running work, not only a reporter: any change the owner asks for while a release runs must be identified and performed, or handed to the agent that owns it, so that a mistake is corrected in place instead of after the release.

## User Experience

The owner types at any time during a running release: drop that task, this task must also do X, replan this release with this feature, stop this release. Each request is answered with what was done and by whom, and the work continues from the corrected state; the owner never resends a request that was understood and never waits for the running iteration to end before the request is taken.

## Roadmap

—

## Goals

- The owner can drop a specific task while the release runs, and the release continues without it.
- The owner can correct what a specific task must do, and the task is worked and judged by the corrected requirements.
- The owner can replan the running release around an added requirement, and the release continues by the new order without a further instruction.
- The owner can stop the running release, and it stays stopped until the owner says otherwise.
- Every one of these requests is answered with the action taken, the work it affected and whether the chat agent did it or handed it on, without the running iteration being cut short.

## Non-Goals

- Adding, removing, changing or moving roadmap items and the plans for later releases.
- Answering status questions about the roadmap, the release stage, the current task stage and the order control passes between agents.
- Turning the delivery of an owner message at the next iteration into a general mechanism; only its effect on these actions is in scope.
- Changing the recorded agent question mechanism, the project modes, the command surface or the terminal behaviour.
- Starting a stopped release or a later release automatically.
- Changing the release version or tag policy.
- Any change in the separate client part of the product.

## User Decisions

| ID | Decision | Source |
|----|----------|--------|
| — | At any moment during a release the owner can ask for the current status and request any changes. | Owner decision log, D-060, recorded from the owner's message, item 2 |
| — | An owner message is handled on the nearest iteration of the main loop, and the iteration in progress is not interrupted. | Owner decision log, D-061, recorded from the owner's message, item 2 |
| — | The chat agent determines the action a request needs and can call it directly or hand control to another agent. | Owner decision log, D-063, recorded from the owner's message, item 2 |
| — | The owner may ask, while work runs, for actions related or unrelated to the current release: add or remove functionality, cancel or change a specific task, add to or correct their own requirements, stop the work on a release, and add to or change the plans for later releases. | Owner decision log, D-064, recorded from the owner's message, item 2 |
| — | The chat agent needs the ability to cancel a task, to change a task's requirements, to replan a release with the new requirements, to stop the work on a release and to update the roadmap; some of this already works and the rest must be added. | Owner decision log, D-065, recorded from the owner's message, item 2 |
| — | Every operation over running work is directly available, and a task can be taken again from its requirements in any state; a cancelled task leaves the work, its requirements are marked and refused on every later path, and what it already produced stays for the release. | Recorded product rules, D-108 |
| — | An unreleased release is always driven to completion and is never idle or terminal. | Recorded product rules, D-113 |
| — | The independent review is the last stage: a task whose review passes is done, and only an explicit owner, controlling or audit decision may resume finished work as separate work. | Recorded product rules, D-120 |
| — | A pause is lifted only by an explicit decision; the product never lifts a pause on its own. | Recorded product rules, D-122 |

## Functional Requirements

- **FR-1**: [Recognising the requested action] While a release is running, an owner message that asks to drop a task, to change what a task must do, to replan the release with an added requirement, or to stop the release is recognised as that request and is not answered as a question about the state of the work.
- **FR-2**: [Recognising the requested action] An owner message that asks for none of these four actions leaves the release and its tasks unchanged, and the answer reports that no action was taken.
- **FR-3**: [Recognising the requested action] When one owner message asks for more than one of these actions, each requested action is carried out and each appears in the answer.
- **FR-4**: [Answering the owner] The answer states which action was carried out, names the task or the release it affected, and says whether the chat agent carried it out itself or handed it to the agent that owns that work.
- **FR-5**: [Answering the owner] The answer describes the work as it stands after the action, never as it stood before it.
- **FR-6**: [Cancelling a task] On the owner's request the named task is cancelled: it is no longer taken for work, no further attempt at it starts, and the rest of the release continues without it.
- **FR-7**: [Cancelling a task] A cancelled task stays visible in the release in a cancelled state that is clearly distinguished from a task that failed, was paused, or was completed.
- **FR-8**: [Cancelling a task] What a cancelled task had already produced stays with the release and is not silently discarded.
- **FR-9**: [Changing a task's requirements] On the owner's request the requirements of the named task are replaced by the requirements the owner states, and the answer shows the requirements that now govern the task.
- **FR-10**: [Changing a task's requirements] The task is then worked and judged against its new requirements, and its earlier requirements no longer govern it.
- **FR-11**: [Replanning the release] On the owner's request the running release is replanned with the owner's stated requirement included, and the release continues from the resulting ordered set of tasks without a further owner instruction.
- **FR-12**: [Replanning the release] A replan keeps the completed tasks of the release completed, and every task that was already in the release either appears in the new order or is recorded as replaced by it; no unit of work disappears without a record.
- **FR-13**: [Replanning the release] The answer to a replan names the requirement the owner added and the tasks the release now holds in their new order.
- **FR-14**: [Stopping the release] On the owner's request the release stops: no further task of that release starts work, and the iteration running at the moment of the request is allowed to finish.
- **FR-15**: [Stopping the release] A release stopped on the owner's request stays stopped until the owner says otherwise, and a later question about the same work reports that the release was stopped and the task it stopped at.
- **FR-16**: [Taking effect without disturbing the running work] Each of these actions takes effect at the next iteration of the work, and the iteration in progress is never cut short by the request.
- **FR-17**: [Taking effect without disturbing the running work] An action the chat agent cannot carry out is answered as not carried out with the reason, and the running work is left unchanged.

## User Stories

- As the owner, I want to drop a wrong task while the release runs so that I do not have to wait for the whole release before correcting it.
- As the owner, I want to tell the chat agent what a task must additionally do so that the task is worked and judged by the requirements I actually want.
- As the owner, I want to add a requirement to the running release and have it replanned around it so that I do not lose the work already done.
- As the owner, I want to stop a release that has gone the wrong way and have it stay stopped so that the product does not carry on without me.
- As the owner, I want every such request answered with what was done and by whom so that I know whether the change has already happened or is with the agent that owns it.

## Acceptance Criteria

- **AC-1**: [Recognising the requested action] With a release running, an owner message asking to drop the task in progress is handled as a cancellation and is not answered with a report of the release state.
- **AC-2**: [Recognising the requested action] An owner message that only asks where the work stands leaves the release, its stages and its tasks exactly as they were.
- **AC-3**: [Recognising the requested action] An owner message that asks both to change what a task must do and to replan the release produces both results, and the answer names both.
- **AC-4**: [Answering the owner] The answer to a cancellation names the cancelled task and states whether the chat agent cancelled it itself or handed the request to the owning agent.
- **AC-5**: [Answering the owner] The answer to a stop request reports the release as stopped, and a later question about the same work reports it as stopped at the task where it stopped.
- **AC-6**: [Cancelling a task] After a cancellation no further attempt at that task starts, and the release goes on with its other tasks.
- **AC-7**: [Cancelling a task] The cancelled task is shown in the release as cancelled and is not shown as failed, paused or completed.
- **AC-8**: [Cancelling a task] Work the cancelled task had already produced before the cancellation remains part of the release.
- **AC-9**: [Changing a task's requirements] After the change the task's requirements are the ones the owner stated, and the requirements that governed it before the change are no longer present among them.
- **AC-10**: [Changing a task's requirements] A task whose requirements changed is worked against the new requirements, and its independent judgement of the result weighs the new requirements rather than the old ones.
- **AC-11**: [Replanning the release] A replan performed while the release runs yields an ordered set of tasks that contains a task covering the requirement the owner added.
- **AC-12**: [Replanning the release] After a replan the completed tasks are still completed, and every task that was in the release before the replan is either present in the new order or recorded as replaced by it.
- **AC-13**: [Replanning the release] After a replan the release continues by itself and its next task starts without a further owner instruction, and the answer names the added requirement.
- **AC-14**: [Stopping the release] After a stop no task of that release starts work, and the iteration that was running when the request arrived finishes with its result kept.
- **AC-15**: [Stopping the release] A release stopped on the owner's request is not started again by the product itself and starts again only after an owner instruction.
- **AC-16**: [Taking effect without disturbing the running work] An action requested while an iteration is running is carried out at the next iteration, and the result of the iteration that was running is not lost.
- **AC-17**: [Taking effect without disturbing the running work] A request the chat agent cannot carry out is answered as not carried out with the reason, and the release and its tasks are unchanged.

## Work Packages

### 1. Recognising what the owner asked for
- [Recognising the requested action] While a release is running, an owner message that asks to drop a task, to change what a task must do, to replan the release with an added requirement, or to stop the release is recognised as that request and is not answered as a question about the state of the work.
- [Recognising the requested action] An owner message that asks for none of these four actions leaves the release and its tasks unchanged, and the answer reports that no action was taken.
- [Recognising the requested action] When one owner message asks for more than one of these actions, each requested action is carried out and each appears in the answer.
- [Recognising the requested action] With a release running, an owner message asking to drop the task in progress is handled as a cancellation and is not answered with a report of the release state.
- [Recognising the requested action] An owner message that only asks where the work stands leaves the release, its stages and its tasks exactly as they were.
- [Recognising the requested action] An owner message that asks both to change what a task must do and to replan the release produces both results, and the answer names both.

### 2. Answering the owner truthfully
- [Answering the owner] The answer states which action was carried out, names the task or the release it affected, and says whether the chat agent carried it out itself or handed it to the agent that owns that work.
- [Answering the owner] The answer describes the work as it stands after the action, never as it stood before it.
- [Answering the owner] The answer to a cancellation names the cancelled task and states whether the chat agent cancelled it itself or handed the request to the owning agent.
- [Answering the owner] The answer to a stop request reports the release as stopped, and a later question about the same work reports it as stopped at the task where it stopped.

### 3. Cancelling a task
- [Cancelling a task] On the owner's request the named task is cancelled: it is no longer taken for work, no further attempt at it starts, and the rest of the release continues without it.
- [Cancelling a task] A cancelled task stays visible in the release in a cancelled state that is clearly distinguished from a task that failed, was paused, or was completed.
- [Cancelling a task] What a cancelled task had already produced stays with the release and is not silently discarded.
- [Cancelling a task] After a cancellation no further attempt at that task starts, and the release goes on with its other tasks.
- [Cancelling a task] The cancelled task is shown in the release as cancelled and is not shown as failed, paused or completed.
- [Cancelling a task] Work the cancelled task had already produced before the cancellation remains part of the release.

### 4. Changing a task's requirements
- [Changing a task's requirements] On the owner's request the requirements of the named task are replaced by the requirements the owner states, and the answer shows the requirements that now govern the task.
- [Changing a task's requirements] The task is then worked and judged against its new requirements, and its earlier requirements no longer govern it.
- [Changing a task's requirements] After the change the task's requirements are the ones the owner stated, and the requirements that governed it before the change are no longer present among them.
- [Changing a task's requirements] A task whose requirements changed is worked against the new requirements, and its independent judgement of the result weighs the new requirements rather than the old ones.

### 5. Replanning the running release
- [Replanning the release] On the owner's request the running release is replanned with the owner's stated requirement included, and the release continues from the resulting ordered set of tasks without a further owner instruction.
- [Replanning the release] A replan keeps the completed tasks of the release completed, and every task that was already in the release either appears in the new order or is recorded as replaced by it; no unit of work disappears without a record.
- [Replanning the release] The answer to a replan names the requirement the owner added and the tasks the release now holds in their new order.
- [Replanning the release] A replan performed while the release runs yields an ordered set of tasks that contains a task covering the requirement the owner added.
- [Replanning the release] After a replan the completed tasks are still completed, and every task that was in the release before the replan is either present in the new order or recorded as replaced by it.
- [Replanning the release] After a replan the release continues by itself and its next task starts without a further owner instruction, and the answer names the added requirement.

### 6. Stopping the release
- [Stopping the release] On the owner's request the release stops: no further task of that release starts work, and the iteration running at the moment of the request is allowed to finish.
- [Stopping the release] A release stopped on the owner's request stays stopped until the owner says otherwise, and a later question about the same work reports that the release was stopped and the task it stopped at.
- [Stopping the release] After a stop no task of that release starts work, and the iteration that was running when the request arrived finishes with its result kept.
- [Stopping the release] A release stopped on the owner's request is not started again by the product itself and starts again only after an owner instruction.

### 7. Acting without disturbing the running work
- [Taking effect without disturbing the running work] Each of these actions takes effect at the next iteration of the work, and the iteration in progress is never cut short by the request.
- [Taking effect without disturbing the running work] An action the chat agent cannot carry out is answered as not carried out with the reason, and the running work is left unchanged.
- [Taking effect without disturbing the running work] An action requested while an iteration is running is carried out at the next iteration, and the result of the iteration that was running is not lost.
- [Taking effect without disturbing the running work] A request the chat agent cannot carry out is answered as not carried out with the reason, and the release and its tasks are unchanged.

## End-to-end Scope

—

## Scope Boundaries

- Recognising, from an owner's free-text message during a running release, a request to cancel a task, to change a task's requirements, to replan the release or to stop the release.
- Carrying out the recognised action, either by the chat agent itself or by handing the request to the agent that owns that work.
- Answering with the action taken, the work it affected and whether the chat agent performed it or handed it on.
- Keeping the running iteration intact while the request is taken at the next iteration.
- Leaving running work untouched when the owner's message asks for none of these actions.
- Adding, removing, changing or moving roadmap items and the plans for later releases.
- Answering status questions about the roadmap, the release stage, the current task stage and the order control passes between agents.
- Turning the delivery of an owner message at the next iteration into a general mechanism; only its effect on these actions is in scope.
- Changing the recorded agent question mechanism, the project modes, the command surface or the terminal behaviour.
- Starting a stopped release or a later release automatically.
- Changing the release version or tag policy.
- Any change in the separate client part of the product.

## Risks

- Recognising intent from free text can misfire: a status question phrased like an instruction could stop or replan running work, while an instruction phrased like a question could be ignored; the requirement that a non-action message changes nothing guards only one direction, and ambiguous wordings remain a judgement the chat agent makes.
- Replanning while a task is in progress can drop work already started; keeping completed tasks and recording every replaced task constrains it, but how the remaining work is cut is still a judgement that can waste work.
- Stopping a release sits in tension with the standing rule that an unreleased release is always driven to completion; unless the owner's stop is recorded as an explicit owner instruction, the product would resume the release on its own and contradict the owner.
- Cancelling a task can leave what it produced unowned; the requirement that this work stays with the release does not decide who takes it over, and that question can surface later and must be routed rather than left aside.
- Changing a task's requirements while it runs can leave the work built against requirements that no longer apply; if the change is not what both the work and the independent judgement use, a task can be judged complete against requirements nobody asked for.
- A request understood but not carried out must be reported as such; an answer that claims the change happened when it was only handed on misleads the owner about who will act and when.
- The real interactive session that demonstrates all of these actions to the owner arrives later in the line of work; until it exists, a regression in how they behave in a live session would only be caught by the full end-to-end set of the whole line of work.

## Open Questions

- None.

## Assumptions

- A message that asks for several of these actions is handled so that each named action is carried out, in the order the owner stated them.
- Changing a task's requirements replaces the task's functional requirements; the task's scope and the criteria it is judged by follow from the new requirements.
- Replanning is scoped to the release that is running; the roadmap and the later releases of the line of work belong to a different part of the same work.
- The chat agent either performs an action itself or hands it to the agent that owns that work; both outcomes are acceptable provided the answer says which.
- Cancellation is a state of its own, distinct from pause, failure, block and completion, so the release record can tell them apart.
- The real interactive session that demonstrates all of these actions together belongs to a later part of this line of work; the full end-to-end set is exercised once for the whole line of work.

## Related Documents

- `docs/program/decisions.md`

## Revision History

- 1.0 — 2026-12-13 — Initial specification: the chat agent recognises and carries out, or hands on, a cancellation of a task, a change of a task's requirements, a replan of the running release and a stop of the release, and states which it did.
- 1.1 — 2026-12-13 — Grouped requirements and acceptance into cohesive packages with numeric indices.
- 1.2 — 2026-12-13 — Named every work package and removed remaining implementation detail from the behaviour text.
