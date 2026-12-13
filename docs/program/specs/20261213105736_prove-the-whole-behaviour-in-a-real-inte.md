# Task Spec: Prove the whole behaviour in a real interactive session

## Document Information

| Field | Value |
|-------|-------|
| Feature | Prove the whole behaviour in a real interactive session |
| Project | — |
| Task | `20261213105736_prove-the-whole-behaviour-in-a-real-inte` |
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

Forgel has been changed so that a large request is sized by volume into a roadmap of releases with only the first one planned, and so that the chat agent answers about and acts on the running work without interrupting it. None of this behaviour has ever been observed together in one real interactive session against the real engine. Every earlier proof covers a single piece in isolation, so a regression that removes the sizing statement, the roadmap, a truthful status answer, a change carried out while a release runs, or the non-interrupting delivery of an owner message can pass unnoticed.

**Outcome:** One real interactive session against the real engine shows, in front of an observer and end to end, the sizing statement on a large request, the roadmap it records, the plan confined to the first release, truthful answers about the release, the task and the flow of control, every change action either carried out or handed to the owning agent with the answer stating which, and an owner message taken at the next iteration while the running iteration completes untouched. The session's verification ends red whenever any of these behaviours is missing.

## Product Intent

The owner wants Forgel to stop treating every request as one release: a request that genuinely needs several large iterations must become a sequence of releases held on a roadmap, with only the first planned now, and that roadmap must stay a working tool the owner edits and the chat agent reads. In parallel the chat agent must become an operative channel over the running work — the owner asks where the work stands and gets a true answer, and any change the owner asks for is identified and performed or handed to the agent that owns it on the next iteration of the main loop.

## User Experience

The owner writes a large request as usual. Before any plan exists, Forgel states the sizing it took: either the request is one release and planning starts, or it is several releases, the first of which is planned and the rest appear as named later releases with their functionality. While the release runs, the owner types at any time: where are we, and gets the current stage of the release and of the running task together with the roadmap and the order in which control passes between agents; drop that task, change what a task must do, replan the release with this added feature, stop this release, move that item to the next release, and each is carried out or handed to the owning agent, with the answer stating which. Nothing the owner says waits for the running iteration to end, and nothing the owner says cuts the running iteration short.

## Roadmap

—

## Goals

- A real interactive session against the real engine shows the sizing statement, the roadmap it records and the plan confined to the first release.
- The same session shows truthful answers about the roadmap, the release and its stage, the current task and its stage, and the order in which control passes between agents.
- The same session shows each change action the owner may ask for carried out or handed to the owning agent, with the answer stating which.
- The same session shows an owner message taken at the next iteration while the running iteration completes untouched.
- The session's result is red whenever any of these behaviours is missing, so it can no longer dissolve silently.

## Non-Goals

- Starting a later roadmap release automatically once the first one is published.
- Letting an agent add, remove, change or reorder roadmap items without an owner decision.
- Changing the interactive client's rendering, project modes, command surface or terminal behaviour.
- Replacing the recorded agent question mechanism.
- Changing the sizing criteria, the planner or the auditor.
- Changing the release version or tag policy.

## User Decisions

| ID | Decision | Source |
|----|----------|--------|
| — | Before planning, the product agent estimates the volume of work and decides whether the request goes to the planner as one release or is split into several. | D-053, owner message item 1 |
| — | The product agent has access to the full repository-reading toolset and to web search and web fetch so it can research when the volume estimate needs it. | D-054, owner message item 1 |
| — | The split is decided by the volume of work and not by the number of independent work streams: a relatively compact request stays one release, and one release may contain several unrelated features. | D-055, owner message item 1 |
| — | Only the first release of a split request is handed to the planner; every later release is recorded on the roadmap with its own set of functionality. | D-056, owner message item 1 |
| — | The agents that work with the owner's decisions, the planner and the auditor, must know the new behaviour and account for the bounded volume of one release. | D-057, owner message item 1 |
| — | The roadmap is living: the owner can later add to it, remove from it, change items and move them from one release to another. | D-058, owner message item 1 |
| — | The chat agent has access to the roadmap as an operative working tool. | D-059, owner message item 1 |
| — | At any moment during a release the owner can ask for the current status and request any changes. | D-060, owner message item 2 |
| — | An owner message is handled in the main loop on the nearest iteration, and the iteration in progress is not interrupted. | D-061, owner message item 2 |
| — | The chat agent has access to the roadmap, the current release and its current stage, the current task and its stage, and the runtime's control flow, and answers any question about them. | D-062, owner message item 2 |
| — | The chat agent determines the action a request needs and can call it directly or hand control to another agent. | D-063, owner message item 2 |
| — | The owner may ask, while work runs, for actions related or unrelated to the current release: add or remove functionality, cancel or change a specific task, add to or correct their own requirements, stop the work on a release, and add to or change the plans for later releases. | D-064, owner message item 2 |
| — | The chat agent needs the ability to cancel a task, to change a task's requirements, to replan a release with the new requirements, to stop the work on a release and to update the roadmap. | D-065, owner message item 2 |
| — | End-to-end verification is the real user experience on the full product stack: an interactive console product is verified as a real interactive session, user behaviour is never replaced by a stub, a fake screen, a recorded transcript or simulated input, and a skipped check is never a pass. | D-112 (FORGEL.md Native Rules) and the project's end-to-end verification rules |
| — | Real-terminal end-to-end verification remains mandatory and must fail on a regression. | D-051 (and D-019, D-020 for the client surface) |
| — | A task is proven by the unit tests of its repository plus only the end-to-end commands its specification declares as affected; the release audit runs the full declared set once. | FORGEL.md Tests and the project rules |

## Functional Requirements

- **FR-1**: [R1] In a real interactive session against the real engine, a product request whose volume needs several large iterations is answered with a sizing statement, given before any plan exists, that states the split and names each resulting release together with the functionality it covers.
- **FR-2**: [R2] In that session the roadmap of the split request is readable from the conversation, lists the later releases in order with the functionality each covers, and the plan that follows covers only the first release.
- **FR-3**: [R3] In that session a product request of compact volume is answered as one release, planning starts for it, and no later release is recorded.
- **FR-4**: [R4] In that session a product request that combines several unrelated features of compact volume is answered as one release rather than split.
- **FR-5**: [R5] While a release runs in that session, a question about where the work stands is answered with the current release and its current stage, the current task and its current stage, and the roadmap, and the answer matches the state the engine held at the moment the question was answered.
- **FR-6**: [R6] While a release runs in that session, a question about the order in which control passes between agents is answered correctly from the project's current process description.
- **FR-7**: [R7] While the release runs, the owner's request to cancel a specific task is carried out or handed to the owning agent, the answer states which, and the task is no longer running afterwards.
- **FR-8**: [R8] While the release runs, the owner's request to change what a specific task must do is carried out or handed to the owning agent, the answer states which, and the task's requirements afterwards hold the change.
- **FR-9**: [R9] The owner's request to replan the release with an added feature is carried out or handed to the owning agent, the answer states which, and the release's plan afterwards holds the added feature.
- **FR-10**: [R10] The owner's request to stop the work on the release is carried out or handed to the owning agent, the answer states which, and the release is no longer running afterwards.
- **FR-11**: [R11] The owner's request to move an item to a later release is carried out or handed to the owning agent, the answer states which, and the roadmap afterwards holds that item in the later release and no longer in its earlier place.
- **FR-12**: [R12] A message the owner writes while an iteration of the main loop is running is taken at the next iteration, and the iteration that was running completes and delivers its own result without being cut short.
- **FR-13**: [R13] The real interactive session is judged step by step, each step naming what was expected and what was observed; a step that cannot be exercised counts as a failure and never as a skip, and one failed step leaves the session's result red.

## User Stories

- As the owner, I want to watch a large request being sized in a real session so that I see with my own eyes that it becomes a roadmap of releases instead of one impossible plan.
- As the owner, I want to read the roadmap of later releases in the session so that what comes next is visible before anything is planned.
- As the owner, I want to ask where the work stands while it runs and get the true stage of the release and of the task so that I do not have to guess.
- As the owner, I want to cancel a task or change what a task must do from the session so that a mistake is corrected while the work runs.
- As the owner, I want to replan the release, stop the release or move an item to a later release from the session so that the plan follows my priorities mid-flight.
- As the owner, I want the answer to say whether my request was carried out or handed to another agent so that I know what actually happened.
- As the owner, I want my message taken without the running iteration being thrown away so that no work is wasted when I speak.

## Acceptance Criteria

- **AC-1**: [AC1] The session shows, for a request the sizing judged to need several releases, a statement naming each release and the functionality it covers, given before any plan exists.
- **AC-2**: [AC2] The session shows the roadmap with the later releases in order and the functionality each covers, and the plan afterwards covers only the first release.
- **AC-3**: [AC3] The session shows a compact request accepted as one release with no later release recorded.
- **AC-4**: [AC4] The session shows a request combining several unrelated compact features accepted as one release instead of split.
- **AC-5**: [AC5] While the release runs, the session shows a status question answered with the current release and its stage, the current task and its stage and the roadmap, matching the state the engine held at the moment of the answer.
- **AC-6**: [AC6] While the release runs, the session shows a question about the order in which control passes between agents answered correctly.
- **AC-7**: [AC7] The session shows the owner's request to cancel a task carried out or handed to the owning agent, states which, and shows the task no longer running afterwards.
- **AC-8**: [AC8] The session shows the owner's request to change a task's requirements carried out or handed to the owning agent, states which, and shows the task's requirements holding the change afterwards.
- **AC-9**: [AC9] The session shows the owner's request to replan the release with an added feature carried out or handed to the owning agent, states which, and shows the release plan holding the added feature afterwards.
- **AC-10**: [AC10] The session shows the owner's request to stop the release carried out or handed to the owning agent, states which, and shows the release no longer running afterwards.
- **AC-11**: [AC11] The session shows the owner's request to move an item to a later release carried out or handed to the owning agent, states which, and shows the roadmap holding the item in the later release afterwards.
- **AC-12**: [AC12] The session shows a message written while an iteration runs taken at the next iteration while the running iteration's own result still arrives complete and uncut.
- **AC-13**: [AC13] When a step of the session is not exercised or a judged behaviour is missing, the session's result is red and names the missing behaviour instead of passing.

## Work Packages

### 1. Sizing statement and roadmap of a split request
- [R1] In a real interactive session against the real engine, a product request whose volume needs several large iterations is answered with a sizing statement, given before any plan exists, that states the split and names each resulting release together with the functionality it covers.
- [R2] In that session the roadmap of the split request is readable from the conversation, lists the later releases in order with the functionality each covers, and the plan that follows covers only the first release.
- [AC1] The session shows, for a request the sizing judged to need several releases, a statement naming each release and the functionality it covers, given before any plan exists.
- [AC2] The session shows the roadmap with the later releases in order and the functionality each covers, and the plan afterwards covers only the first release.

### 2. Volume decision for compact and multi-feature requests
- [R3] In that session a product request of compact volume is answered as one release, planning starts for it, and no later release is recorded.
- [R4] In that session a product request that combines several unrelated features of compact volume is answered as one release rather than split.
- [AC3] The session shows a compact request accepted as one release with no later release recorded.
- [AC4] The session shows a request combining several unrelated compact features accepted as one release instead of split.

### 3. Truthful answers about the running work and the flow of control
- [R5] While a release runs in that session, a question about where the work stands is answered with the current release and its current stage, the current task and its current stage, and the roadmap, and the answer matches the state the engine held at the moment the question was answered.
- [R6] While a release runs in that session, a question about the order in which control passes between agents is answered correctly from the project's current process description.
- [AC5] While the release runs, the session shows a status question answered with the current release and its stage, the current task and its stage and the roadmap, matching the state the engine held at the moment of the answer.
- [AC6] While the release runs, the session shows a question about the order in which control passes between agents answered correctly.

### 4. Owner actions on the running task
- [R7] While the release runs, the owner's request to cancel a specific task is carried out or handed to the owning agent, the answer states which, and the task is no longer running afterwards.
- [R8] While the release runs, the owner's request to change what a specific task must do is carried out or handed to the owning agent, the answer states which, and the task's requirements afterwards hold the change.
- [AC7] The session shows the owner's request to cancel a task carried out or handed to the owning agent, states which, and shows the task no longer running afterwards.
- [AC8] The session shows the owner's request to change a task's requirements carried out or handed to the owning agent, states which, and shows the task's requirements holding the change afterwards.

### 5. Owner actions on the release and the roadmap
- [R9] The owner's request to replan the release with an added feature is carried out or handed to the owning agent, the answer states which, and the release's plan afterwards holds the added feature.
- [R10] The owner's request to stop the work on the release is carried out or handed to the owning agent, the answer states which, and the release is no longer running afterwards.
- [R11] The owner's request to move an item to a later release is carried out or handed to the owning agent, the answer states which, and the roadmap afterwards holds that item in the later release and no longer in its earlier place.
- [AC9] The session shows the owner's request to replan the release with an added feature carried out or handed to the owning agent, states which, and shows the release plan holding the added feature afterwards.
- [AC10] The session shows the owner's request to stop the release carried out or handed to the owning agent, states which, and shows the release no longer running afterwards.
- [AC11] The session shows the owner's request to move an item to a later release carried out or handed to the owning agent, states which, and shows the roadmap holding the item in the later release afterwards.

### 6. Owner message taken while an iteration runs
- [R12] A message the owner writes while an iteration of the main loop is running is taken at the next iteration, and the iteration that was running completes and delivers its own result without being cut short.
- [AC12] The session shows a message written while an iteration runs taken at the next iteration while the running iteration's own result still arrives complete and uncut.

### 7. A missing behaviour leaves the session red
- [R13] The real interactive session is judged step by step, each step naming what was expected and what was observed; a step that cannot be exercised counts as a failure and never as a skip, and one failed step leaves the session's result red.
- [AC13] When a step of the session is not exercised or a judged behaviour is missing, the session's result is red and names the missing behaviour instead of passing.

## End-to-end Scope

—

## Scope Boundaries

- A real interactive session against the real engine in which the owner writes a large product request and observes the sizing statement before any plan exists.
- The same session showing the roadmap of later releases, each named with the functionality it covers, and the plan confined to the first release.
- The same session showing a compact request, and a request of several unrelated compact features, each accepted as one release.
- The same session, while a release runs, answering a status question with the current release and its stage, the current task and its stage, and the roadmap.
- The same session answering a question about the order in which control passes between agents.
- The same session carrying out, and stating as carried out or handed to the owning agent, the owner's requests to cancel a task and to change a task's requirements.
- The same session carrying out, and stating as carried out or handed to the owning agent, the owner's requests to replan the release, to stop the release and to move an item to a later release.
- The same session taking an owner message written during a running iteration at the next iteration of the main loop while the running iteration completes without being cut short.
- The session's verification ending red whenever any of these behaviours is missing, so the behaviour cannot silently dissolve.
- Starting a later roadmap release automatically once the first one is published.
- Letting an agent add, remove, change or reorder roadmap items without an owner decision.
- Changing the interactive client's rendering, project modes, command surface or terminal behaviour.
- Replacing the recorded agent question mechanism.
- Changing the sizing criteria, the planner or the auditor.
- Changing the release version or tag policy.

## Risks

- Because the external model's answers are supplied by the verification arrangement, the session proves what the engine does with those answers rather than how a live model would size a request; a live model may size differently and the session would still be green.
- The roadmap and the sizing statement can be shown once and then drift from the recorded state; the session must be judged on what the engine recorded, not on what the dialogue happened to print.
- A status answer can be produced from state read at an earlier moment and still look right; only comparing it with the state held at the moment of the answer makes the behaviour meaningful.
- Taking an owner message at the next iteration can be mistaken for interrupting the running one; unless the session also shows the running iteration's own result arriving complete, non-interruption is not proven.
- A long session can run past its allotted time and be reported as a pass; a step that did not exercise its behaviour has to leave the result red.
- One behaviour can hide behind another exercised in the same step; each judged behaviour needs its own named step.
- If the supplied answers are adjusted to fit a broken engine, the proof turns green on a product that regressed; the result must be judged on the behaviour, not on the answers matching.

## Open Questions

- None.

## Assumptions

- The engine's own interactive session is the user surface proven here; the client's terminal surface belongs to the client side of the product and is proven by its own verification.
- The conversation is where the owner sees the sizing statement and the roadmap, because the chat agent reads the same state.
- During the proof the external model's answers are supplied by the verification arrangement used for the project's other offline checks; everything the engine does with those answers stays real.
- A request is judged compact or large by the volume of work, so a session that includes a compact multi-feature request and a genuinely large request exercises both sides of the decision.
- A roadmap change and a release replan stay separate actions: moving an item into the current release is a replan, moving it between later releases is a roadmap change, and a request that does both performs both in that order.
- After the first release of a split request is published, Forgel stops and reports the roadmap; starting the next release remains the owner's decision.

## Related Documents

- FORGEL.md
- AGENTS.md
- environment.yaml
- tests/e2e/README.md
- docs/program/decisions.md

## Revision History

- 1.0.0 — initial specification for the task that proves the sizing, roadmap, live answers, running-work actions and non-interrupting delivery in a real interactive session against the real engine.
- 1.1.0 — split the requirements and acceptance into cohesive work packages of at most four acceptance criteria each and removed implementation detail from requirements, acceptance, constraints, goals, user stories, risks and assumptions.
- 1.2.0 — gave every work package an explicit name and title so no package is unnamed, and kept the wording free of commands, file paths, identifiers and runtime steps.
- 1.3.0 — expressed the work packages as their own grouped entries with integer indices covering every requirement and acceptance criterion exactly once.
