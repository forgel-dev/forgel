# Task Spec: Replan the current release for a request that changes it

## Document Information

| Field | Value |
|-------|-------|
| Feature | Replan the current release for a request that changes it |
| Project | — |
| Task | `20261223135007_replan-the-current-release-for-a-request` |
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

While the daemon works on a release, the owner can send a message that changes the release currently in progress. Today that message is not routed into replanning of that release, so a change to the running release never reaches the work, and a replan started from a message risks touching the roadmap, the product description, other requests or other releases — or destroying the progress of work already in flight. The engine needs the release-change branch of owner-message handling: the request is routed to a replan of the current release alone, the running work is suspended while the message is handled, and the release continues under the new plan once handling finishes.

**Outcome:** An owner message asking to change the release in progress is handled as a change to that release and routed to replanning of that release. When background work is running at that moment, the step in progress completes first and nothing is cut off mid-step; the work pauses while the message is handled and is not abandoned, and what it already produced is preserved. The release is replanned in place: the added requirement appears in the new plan and in the tasks the plan creates, completed tasks stay completed with their results, and the release's tasks that were not completed — including the task that was running when the message arrived — are recorded as replaced by the new plan and receive no further work, while the work done so far is carried into the new plan. No volume sizing runs, and the product description, the roadmap, the sizing and recorded requests of other work, and every other release with its tasks stay unchanged. A replan that produces no plan leaves the running release exactly as it was. Once handling finishes the release continues with the tasks of the new plan, and the owner is told what happened. The behaviour is proven by the project's own checks and, for the routed replan taken up at a step boundary, by the declared real end-to-end run of the release lifecycle.

## Product Intent

Forgel is an autonomous software studio whose work the owner follows and steers in real time: the owner must be able to change the release being worked on at that moment and see that change enter the running work confined to that release, without losing progress and without disturbing the rest of the plan.

## User Experience

Watching a release being worked on, the owner writes a message asking for something in that release to be added, changed or dropped. The step the agent is in finishes, background work pauses, the owner gets an answer stating that the release was replanned with the added requirement, showing the new task order, the completed tasks that stayed and the tasks recorded as replaced — including the task that was running, whose work so far is carried into the new plan — and then the work continues with the tasks of the new plan. Nothing else the owner set moves: the roadmap, the product description, other releases and the requests behind them stay exactly as they were. If the replan cannot produce a plan, the owner is told that no plan was produced and that the release was not changed, and the work goes on as before.

## Roadmap

—

## Goals

- A request that changes the current release is routed to replanning of that release alone.
- Background work is suspended at a step boundary while the request is handled and is not cut off mid-step.
- The replanned release keeps its identity, carries the added requirement in its new plan, keeps its completed tasks and records its unfinished tasks — including the one that was running — as replaced, with their work carried into the new plan.
- Nothing outside the replanned release changes: no sizing, no product description or roadmap change, no change to the sizing and requests of other work, no change to other releases or their tasks.
- If no plan can be produced, the running release stays exactly as it was and the owner is told so.
- Once handling finishes the release continues with the tasks of the new plan.
- The owner's answer states the release was replanned with the added requirement and shows the new order, the completed tasks kept and the tasks replaced — or that nothing was produced and nothing changed.
- The behaviour is proven: the routing decision, the confinement, the continuation and the failure safety are demonstrated, and the routed replan is observed in the declared real end-to-end run of the release lifecycle.

## Non-Goals

- The other branches of owner-message handling: answering a question, rewriting a task's requirements, recording an unrelated request on the roadmap while a release is in progress, and handing a request to sizing and planning when no release is current.
- The step-level interruption mechanism itself for every agent; this task covers what happens to the current release once the request has been routed to it.
- The declared real end-to-end scenarios of the other owner-message branches (a question answered, a task respecified, an unrelated request recorded or started, a request started with no current release) and any run of the whole owner-message behaviour; this task declares only the confined-replan scenario it affects.
- Any change to the interactive terminal client; it already sends messages and renders replies.
- Release version assignment, release audit and publication.
- Choosing the next release, activating a roadmap entry, or changing the release policy.
- Adding a new user-visible entry point or surface for changing a release.

## User Decisions

| ID | Decision | Source |
|----|----------|--------|
| — | D-103: replanning an existing release is fully confined to that release — no sizing, no recalculation or change of the roadmap, the product description, other requests' sizing or any other release; the requirements added during the replan belong to the replanned release and must enter its new plan; roadmap entries and the sizing of other requests stay untouched. | Owner message, 2026-12-17, requirement 1 ('Перепланировка существующего релиза должна быть полностью ограничена этим одним релизом…') |
| — | D-107: all user-message handlers live inside the runtime, and a user message interrupts any agent's background processing only after its current step completes (one model call or one tool call, for every agent, not just the coding agent) — one step, not the whole task — then control passes to the chat agent until it finishes handling the message. | Owner message ('Поменять порядок и место обработки пользовательских сообщений — все обработчики должны жить внутри демона…'), recorded as D-107 |
| — | D-108: the chat agent routes the message — a request to change the current release replans that release; a request to change a task's requirements rewrites that task; a question is answered directly; an unrelated request is recorded on the roadmap while a release has work in progress or handed to sizing and planning immediately when there is no current release. | Owner message, item 2 ('Агент чата должен решить куда дальше передать запрос…'), recorded as D-108 |
| — | D-120: user messages and all commands are processed inside the runtime's single main loop; a user message preempts background work after one completed step for any agent, and the chat agent decides where to route the request. | Owner message on moving user-message handling and command processing into the daemon, recorded as D-120 |
| — | D-121: the engine may be changed in this work if that is required to achieve the goal. | Owner message ('Да можешь менять движок в этом релизе если это требуется'), recorded as D-121 |
| — | D-123: automated tests that read documentation text are forbidden; documentation correctness is established by review of the text. | Owner messages on the rule prohibiting documentation tests, recorded as D-123 |
| — | Recorded owner answer to planner question q-c0c4bc127209, read for this task as settling what a current release is: any current release — running, planned, paused or between its tasks — is a current release, and a finished or stopped release is not. | Plan notes, binding owner choice 'Recorded whenever a release is current' to question q-c0c4bc127209 |

## Functional Requirements

- **FR-1**: An owner message that asks to change the release in progress — adding, changing or dropping requirements or functionality of that release — is handled as a change to that release and routed to replanning of that release.
- **FR-2**: The release replanned for such a message is the release in progress: one that is still open, whether work is running on it, it is planned, it is paused or it is between its tasks; a finished or stopped release is not the current release; when the owner names no release, the release in progress is the one replanned even when the project also holds a published release and a later queued release.
- **FR-3**: A message that changes only one task's requirements is not routed as a change to the release.
- **FR-4**: The current release is replanned in place: it keeps its identity in the project's records and receives a new plan in which the requirement the owner added appears, both in the plan and in the tasks that plan creates.
- **FR-5**: Tasks of the replanned release that were already completed stay completed, keep their results and stay in the release; tasks of that release that were not completed — including the task that was running when the message arrived — are recorded as replaced by the new plan and receive no further work.
- **FR-6**: Work already done on an unfinished task of the replanned release is carried into the new plan instead of being lost, and the task order recorded for the release afterwards consists of the new plan's tasks together with the completed tasks kept from before.
- **FR-7**: The owner receives an answer for a carried-out replan that states the release was replanned, names the added requirement, shows the resulting task order, and names the completed tasks kept and the tasks recorded as replaced.
- **FR-8**: No volume sizing step runs as part of a release replanned from an owner message.
- **FR-9**: The product description, the roadmap, and the recorded sizing and recorded requests of other work are unchanged by the routed replan.
- **FR-10**: Every other release and every task outside the replanned release — records, state and progress — is unchanged by the routed replan.
- **FR-11**: When the message arrives while background work is running, that work is taken up only at the next step boundary: the step in progress completes before the message is handled and nothing is cut off mid-step, the work pauses while the message is handled and is not abandoned, and what it produced is preserved; once handling finishes the release continues with the tasks of the new plan, while the task that was running and was not completed is recorded as replaced and receives no further work.
- **FR-12**: When the message arrives while no work is running, the same release-change message replans the current release in the same way.
- **FR-13**: Once the handling of a release-change request finishes, the release continues under the new plan: the next work performed for the release comes from the tasks of the new plan, and the release is not left idle, stopped or waiting because of the replan.
- **FR-14**: When the replan produces no plan, the release is left exactly as it was — no task is recorded as replaced or cancelled and the release's records are unchanged — so the running work continues as before; the owner is told that no plan was produced and that the release was not changed.
- **FR-15**: The routing decision is covered so that a change request to the current release being routed to replanning of that release, and a change request to one task not being routed there, are both proven.
- **FR-16**: The confinement of the routed replan is covered so that no sizing and no change to the product description, the roadmap, the sizing and requests of other work, or other releases and their tasks are proven.
- **FR-17**: The continuation of the release under the new plan after handling finishes, and the release staying untouched when no plan is produced, are covered by the project's checks.
- **FR-18**: Existing behaviour and existing coverage stay intact: nothing already proven is weakened, skipped or removed, and the correctness of documentation text is established only by review of that text.
- **FR-19**: In the declared real end-to-end run of the release lifecycle, an owner message that changes the running release is taken up at a step boundary while background work is running, that release is replanned confined to it with the added requirement in its new plan, and the product description, roadmap, other requests' sizing and every other release stay unchanged.

## User Stories

- As the owner, I want a request that changes the release being worked on to replan that release at the next step boundary, so my change enters the running work without throwing away what is already done.
- As the owner, I want that replan confined to that release, so the roadmap, the product description, other requests and other releases stay exactly as I set them.
- As the owner, I want the work to continue with the tasks of the new plan once my request is handled, so I do not have to restart anything.
- As the owner, I want to be told that the release was replanned with my added requirement and see the new order, the completed tasks kept and the tasks replaced — or told that no plan was produced and nothing changed.

## Acceptance Criteria

- **AC-1**: For an owner message asking to change the release in progress, the handling carries out replanning of that release and no other branch: no rewriting of a task's requirements, no roadmap record and no new planning of another release.
- **AC-2**: With the owner naming no release, the release in progress is replanned even when the project holds a published release and a later queued release; a finished or stopped release is not treated as the current release.
- **AC-3**: For an owner message that changes only one task's requirements, the handling remains a task-level request and no release replan is carried out.
- **AC-4**: After a replan of the current release, it is still the same release in the project's records and it carries a new plan in which the added requirement appears, both in the plan and in the tasks the plan created.
- **AC-5**: Completed tasks of that release remain completed with their results inside the release; unfinished tasks — including the one running when the message arrived — are recorded as replaced and receive no further work.
- **AC-6**: The task order recorded for the release afterwards consists of the new plan's tasks together with the completed tasks kept from before, and work done before the replan is carried into the new plan.
- **AC-7**: The answer the owner receives states that the release was replanned, names the added requirement, shows the new task order and lists the completed tasks kept and the tasks recorded as replaced; when no plan was produced, the answer says so and says the release was not changed.
- **AC-8**: No volume sizing step runs as part of a release replanned from an owner message.
- **AC-9**: After the routed replan the product description, the roadmap, and the recorded sizing and recorded requests of other work are identical to what they were before.
- **AC-10**: After the routed replan every other release and every task outside the replanned release is unchanged in record and in state.
- **AC-11**: With background work running, a release-change message is taken up only after the step in progress completes; the work pauses while the message is handled; the unfinished task that was running is recorded as replaced by the new plan and receives no further work, and the work it did before the replan is carried into the new plan.
- **AC-12**: With no work running, the same release-change message replans the current release.
- **AC-13**: After the handling finishes, the work that follows belongs to the tasks of the new plan and the release is neither idle nor stopped because of the replan.
- **AC-14**: When the replan produces no plan, no task is recorded as replaced or cancelled and the release's records are unchanged, so the running work is exactly as it was.
- **AC-15**: The project's own checks reject a change that routes a release-change message to a branch other than replanning of the current release, or that routes a change request to a single task into a release replan.
- **AC-16**: The project's own checks reject a change in which the routed replan runs a volume sizing step or alters the product description, the roadmap, the sizing or requests of other work, or any other release and its tasks.
- **AC-17**: The project's own checks reject a change in which the release does not continue under the new plan after handling, or in which a replan that produced no plan changes the release; everything already proven stays proven, with nothing weakened, skipped or removed.
- **AC-18**: The declared real end-to-end run of the release lifecycle shows a request to change the running release being replanned confined to that release while background work is suspended at a step boundary and the release carries on under the new plan, with the roadmap, product description, other requests' sizing and other releases unchanged.

## Work Packages

### 1. Routing a request that changes the current release
- An owner message that asks to change the release in progress — adding, changing or dropping requirements or functionality of that release — is handled as a change to that release and routed to replanning of that release.
- The release replanned for such a message is the release in progress: one that is still open, whether work is running on it, it is planned, it is paused or it is between its tasks; a finished or stopped release is not the current release; when the owner names no release, the release in progress is the one replanned even when the project also holds a published release and a later queued release.
- A message that changes only one task's requirements is not routed as a change to the release.
- For an owner message asking to change the release in progress, the handling carries out replanning of that release and no other branch: no rewriting of a task's requirements, no roadmap record and no new planning of another release.
- With the owner naming no release, the release in progress is replanned even when the project holds a published release and a later queued release; a finished or stopped release is not treated as the current release.
- For an owner message that changes only one task's requirements, the handling remains a task-level request and no release replan is carried out.

### 2. Replanning the current release in place and reporting the result
- The current release is replanned in place: it keeps its identity in the project's records and receives a new plan in which the requirement the owner added appears, both in the plan and in the tasks that plan creates.
- Tasks of the replanned release that were already completed stay completed, keep their results and stay in the release; tasks of that release that were not completed — including the task that was running when the message arrived — are recorded as replaced by the new plan and receive no further work.
- Work already done on an unfinished task of the replanned release is carried into the new plan instead of being lost, and the task order recorded for the release afterwards consists of the new plan's tasks together with the completed tasks kept from before.
- The owner receives an answer for a carried-out replan that states the release was replanned, names the added requirement, shows the resulting task order, and names the completed tasks kept and the tasks recorded as replaced.
- After a replan of the current release, it is still the same release in the project's records and it carries a new plan in which the added requirement appears, both in the plan and in the tasks the plan created.
- Completed tasks of that release remain completed with their results inside the release; unfinished tasks — including the one running when the message arrived — are recorded as replaced and receive no further work.
- The task order recorded for the release afterwards consists of the new plan's tasks together with the completed tasks kept from before, and work done before the replan is carried into the new plan.
- The answer the owner receives states that the release was replanned, names the added requirement, shows the new task order and lists the completed tasks kept and the tasks recorded as replaced; when no plan was produced, the answer says so and says the release was not changed.

### 3. Confining the replan to that one release
- No volume sizing step runs as part of a release replanned from an owner message.
- The product description, the roadmap, and the recorded sizing and recorded requests of other work are unchanged by the routed replan.
- Every other release and every task outside the replanned release — records, state and progress — is unchanged by the routed replan.
- No volume sizing step runs as part of a release replanned from an owner message.
- After the routed replan the product description, the roadmap, and the recorded sizing and recorded requests of other work are identical to what they were before.
- After the routed replan every other release and every task outside the replanned release is unchanged in record and in state.

### 4. Suspension, continuation and failure safety
- When the message arrives while background work is running, that work is taken up only at the next step boundary: the step in progress completes before the message is handled and nothing is cut off mid-step, the work pauses while the message is handled and is not abandoned, and what it produced is preserved; once handling finishes the release continues with the tasks of the new plan, while the task that was running and was not completed is recorded as replaced and receives no further work.
- When the message arrives while no work is running, the same release-change message replans the current release in the same way.
- Once the handling of a release-change request finishes, the release continues under the new plan: the next work performed for the release comes from the tasks of the new plan, and the release is not left idle, stopped or waiting because of the replan.
- When the replan produces no plan, the release is left exactly as it was — no task is recorded as replaced or cancelled and the release's records are unchanged — so the running work continues as before; the owner is told that no plan was produced and that the release was not changed.
- With background work running, a release-change message is taken up only after the step in progress completes; the work pauses while the message is handled; the unfinished task that was running is recorded as replaced by the new plan and receives no further work, and the work it did before the replan is carried into the new plan.
- With no work running, the same release-change message replans the current release.
- After the handling finishes, the work that follows belongs to the tasks of the new plan and the release is neither idle nor stopped because of the replan.
- When the replan produces no plan, no task is recorded as replaced or cancelled and the release's records are unchanged, so the running work is exactly as it was.

### 5. Proof of routing, confinement, continuation and failure safety
- The routing decision is covered so that a change request to the current release being routed to replanning of that release, and a change request to one task not being routed there, are both proven.
- The confinement of the routed replan is covered so that no sizing and no change to the product description, the roadmap, the sizing and requests of other work, or other releases and their tasks are proven.
- The continuation of the release under the new plan after handling finishes, and the release staying untouched when no plan is produced, are covered by the project's checks.
- Existing behaviour and existing coverage stay intact: nothing already proven is weakened, skipped or removed, and the correctness of documentation text is established only by review of that text.
- In the declared real end-to-end run of the release lifecycle, an owner message that changes the running release is taken up at a step boundary while background work is running, that release is replanned confined to it with the added requirement in its new plan, and the product description, roadmap, other requests' sizing and every other release stay unchanged.
- The project's own checks reject a change that routes a release-change message to a branch other than replanning of the current release, or that routes a change request to a single task into a release replan.
- The project's own checks reject a change in which the routed replan runs a volume sizing step or alters the product description, the roadmap, the sizing or requests of other work, or any other release and its tasks.
- The project's own checks reject a change in which the release does not continue under the new plan after handling, or in which a replan that produced no plan changes the release; everything already proven stays proven, with nothing weakened, skipped or removed.
- The declared real end-to-end run of the release lifecycle shows a request to change the running release being replanned confined to that release while background work is suspended at a step boundary and the release carries on under the new plan, with the roadmap, product description, other requests' sizing and other releases unchanged.

## End-to-end Scope

—

## Scope Boundaries

- Routing an owner message that changes the release in progress into replanning of that release, and keeping a request that changes only one task out of that branch.
- Deciding which release is the current release for such a change request, including when the owner names no release.
- Replanning the current release in place: the new plan contains the added requirement, completed tasks stay completed, unfinished tasks — including the one running at the moment of the message — are recorded as replaced, and work already done is carried into the new plan.
- Confinement of that replan: no sizing, unchanged product description, roadmap, sizing and requests of other work, and unchanged other releases and their tasks.
- Suspension of background work at the step boundary while the message is handled and the release continuing with the tasks of the new plan once handling finishes.
- Failure safety when the replan produces no plan, and the answer the owner receives.
- Coverage of the routing decision, the confinement, the continuation and the failure safety, including the declared real end-to-end run of the release lifecycle in which the owner message that changes the running release is taken up at a step boundary.
- The other branches of owner-message handling: answering a question, rewriting a task's requirements, recording an unrelated request on the roadmap while a release is in progress, and handing a request to sizing and planning when no release is current.
- The step-level interruption mechanism itself for every agent; this task covers what happens to the current release once the request has been routed to it.
- The declared real end-to-end scenarios of the other owner-message branches (a question answered, a task respecified, an unrelated request recorded or started, a request started with no current release) and any run of the whole owner-message behaviour; this task declares only the confined-replan scenario it affects.
- Any change to the interactive terminal client; it already sends messages and renders replies.
- Release version assignment, release audit and publication.
- Choosing the next release, activating a roadmap entry, or changing the release policy.
- Adding a new user-visible entry point or surface for changing a release.

## Risks

- The boundary between a change to the release and a change to one task is decided by a model: a vague routing criterion can send a task-level change into a release replan, or a release-level change into a rewrite of one task's requirements.
- Resolving the current release as the most recently recorded one instead of the open one can replan a published or later queued release when the owner names none.
- Confinement can regress through side effects of replanning — a refreshed product description, a roadmap recalculation or sizing for other requests — that stay invisible unless the surrounding state is compared before and after.
- If the unfinished tasks of the release are recorded as replaced before a plan exists, a replan that pauses for an owner question or fails destroys the running work; the order of confirmation and replacement has to be right.
- Carrying the work of the task that was running into the new plan can silently lose uncommitted files or state if the carry-over misses them, so the replacement of that task must be preceded by a complete capture of what it produced.
- After a replan the release can be left in a state nothing picks up, so the work never continues under the new plan; this needs explicit verification rather than an assumption.
- Much of this behaviour already exists, so coverage can pass while the routed path itself is never exercised, for example when the replan is driven directly instead of from an owner message.
- The declared real scenario can pass while the routing is never observed if it triggers replanning directly instead of through an owner message taken up at a step boundary.
- The current release may hold tasks that are paused, waiting for the controlling agent or carrying leftover files; a replan must not silently drop or resurrect that work.
- Behaviour of the other owner-message branches can be disturbed while the routing of this branch is changed.

## Open Questions

- None.

## Assumptions

- The chat agent already interprets an owner message and can choose an action; this task completes and proves the branch that changes the current release rather than adding a new user-facing entry point.
- Owner messages arriving while background work runs are already taken up at the next step boundary by earlier work of the same plan; this task builds on that boundary rather than redefining it.
- Release replanning already exists and can be carried out confined to one release; the task closes the routed path against the required outcome rather than designing a new planning mode.
- A change to the current release covers adding, changing or dropping its requirements or functionality; a request that changes only one task's requirements belongs to the task branch.
- The current release is the open release of the project, whether work is running on it or it is planned, paused or between its tasks; a finished, stopped or published release is not current.
- Continuing under the new plan means the next work started for the release is taken from the new plan, without any further owner action; the task running when the message arrived is not resumed as such, its work so far being carried into the new plan.
- The declared real end-to-end scenario of the release lifecycle already exercises the owner message that changes the running release; this task brings that scenario into its own affected set rather than adding a new one.

## Related Documents

- FORGEL.md
- AGENTS.md
- docs/engine-behaviour.md
- tests/e2e/README.md

## Revision History

- 1.0.0 — initial specification of the release-change branch of owner-message handling: routing to a confined replan of the current release, suspension and continuation, owner report, failure safety and coverage.
- 1.1.0 — requirements and acceptance grouped into five cohesive work packages, each covering at most four acceptance criteria; implementation detail removed from requirements, acceptance, constraints, goals, user stories, risks and assumptions.
- 1.2.0 — every work package carries a title; wording of requirements, acceptance and constraints reduced to observable behaviour only.
- 1.3.0 — the declared real end-to-end scenario owner_message_confined_replan is declared as affected by this task and the contradicting end-to-end exclusion is dropped; the single observable outcome is stated consistently everywhere — the step in progress completes, the work pauses for handling, the unfinished task that was running is recorded as replaced by the new plan with its work carried into it, and the release continues with the tasks of the new plan.
