# Task Spec: Answer any question about the current work state accurately and in plain language

## Document Information

| Field | Value |
|-------|-------|
| Feature | Answer any question about the current work state accurately and in plain language |
| Project | — |
| Task | `20261227174240_answer-any-question-about-the-current-wo` |
| Plan | `20261227170451_make-forgel-code-and-the-engine-report-w` |
| Repository | `main` |
| Status | Specification |
| Version | 1.0.0 |
| Created | 2026-12-27T17:42:41+00:00 |
| Source | Plan `20261227170451_make-forgel-code-and-the-engine-report-w` |
| Author | Forgel requirements writer |

## Research

—

## Overview

The chat agent does not answer truthfully about where the work stands. While a release has just been chosen and is still being planned it reports that no active release exists, it cannot say which agent is working at the moment or what that agent is doing, and it explains the state with the engine's internal stage names and agent role names that mean nothing to the owner. Because the owner treats these answers as the live picture of the work, an answer that contradicts reality or that cannot be understood makes the whole work report untrustworthy.

**Outcome:** Any question about the current state of the work is answered from the live state as it stands at the moment of the answer: the current release and its stage, including a release that has just been chosen and whose planning is under way, the current task and the concrete stage it is at, which agent is working right now and what it is doing, and the roadmap of later releases. The answer is phrased in ordinary product language about what is happening, what has happened and what comes next. Answering changes nothing in the work, a change in the work appears in the next answer without a restart, and the behaviour is proven in a real interactive session that fails when it regresses.

## Product Intent

The owner wants the chat agent to be a trustworthy, plain-spoken narrator of the running work — matching live reality at every stage, including the moment a release is chosen and being planned, and describing where the work stands in words a user of the product understands instead of internal process labels (D-161).

## User Experience

The owner asks the chat agent, at any moment and in any wording, where the work stands. The answer names the release that is being worked on — even when it has only just been chosen and planning is still going on — says what stage it is at, names the current task and the concrete stage it is in, says which agent is working right now and what it is doing, and lists the later releases that are on the roadmap in recorded order. If nothing is in progress the answer says so plainly instead of naming a release or a task. Everything is put in ordinary words about what is happening, what has already happened and what comes next, so the owner understands it without knowing the engine's internal vocabulary. Asking again after the work has moved gives the new picture straight away.

## Roadmap

—

## Goals

- The chat agent answers any question about the current state of the work from the live state at the moment of the answer, including while a release has just been chosen and planning is under way.
- The answers name the current release and its stage, the current task and its concrete stage, the agent working at the moment and what it is doing, and the later releases on the roadmap.
- The answers are phrased in plain product language the owner can follow, with no internal process labels or role jargon presented as the explanation.
- The behaviour is proven in a real interactive session that fails on regression.

## Non-Goals

- Changing the stages, agents, gates or release policy of the work itself; this task makes the reporting of them truthful, not different.
- Changing the client's screen, its state block, its rendering or any other client behaviour.
- Adding new actions the chat agent can perform on the work; only the accuracy and the wording of its answers change.
- Re-opening the already delivered terminal-responsiveness and typing-latency requirements.
- Introducing a new work stage, gate, agent or record of the process.

## User Decisions

| ID | Decision | Source |
|----|----------|--------|
| — | The chat agent must answer any question about the current state of the work with full correspondence to actual reality — the current release and its stage, the current task and its stage, which agent works and what it does at every stage — and its answers must not use internal jargon the owner cannot understand. | D-161, owner message 2026-12-27, item 5 |
| — | Changes concern Forgel Code mainly, and engine changes are permitted where they are needed. | D-162, owner message 2026-12-27, opening paragraph |
| — | The chat agent has access to the roadmap, the current release and its current stage, the current task and its stage, and the runtime's control flow, and answers any question about them. | D-062, owner message on real-time interaction, item 2 |
| — | The chat agent has access to the roadmap as an operative working tool. | D-059, owner message on roadmaps, item 1 |
| — | At any moment during a release the owner can ask for the current status. | D-060, owner message on real-time interaction, item 2 |
| — | The task line shows the task's concrete stage — every role and stage it passes through — updated in real time, and the release line shows every stage from planning through audit and finalization. | D-159, owner message 2026-12-27, item 3 |
| — | Automated tests that read documentation files are forbidden; documentation correctness is established by review of the text. | D-143 (earlier D-123), owner messages on the rule prohibiting documentation tests |
| — | e2e rules are binding: every scenario has a deterministic verifiable outcome, and state is fully reset between scenarios or groups with a reset cost proportionate to the goal. | D-122 (earlier D-142), owner message introducing the binding e2e rules |

## Functional Requirements

- **FR-1**: When a release has been chosen and its planning is under way, an answer about the current state names that release and states that planning is under way, even though no plan and no task for it has been recorded yet; in that situation the answer is never that no release is in progress.
- **FR-2**: The stage reported for the current release is the stage the release is actually at at the moment of the answer, covering every stage from planning through the work on its tasks, verification, release audit and finalization, and each change of stage is reflected in the next answer.
- **FR-3**: The answer names the current task and the concrete stage that task is at right now — what is being done with it — follows the task as it moves from one stage to the next, and says plainly when no task is in progress.
- **FR-4**: The answer states which agent is working at the moment and what it is doing, at every stage of the work, and states the new working agent and its activity once another agent takes over; it never names an agent or an activity that is not occurring.
- **FR-5**: The answer reports the later releases that are on the roadmap as it stands at that moment, in recorded order; when no roadmap is recorded or it holds no entries the answer says so plainly and names no entry; an edit of the roadmap is reflected in the next answer.
- **FR-6**: Every answer about the state is built from the state of the work at the moment the answer is given, so a change of release, stage, task, working agent or roadmap shows up in the next answer without a restart, and answering a question leaves the records of the release, the tasks and the roadmap unchanged.
- **FR-7**: Answers about the state describe the work in ordinary product language — what is happening now, what has already happened and what comes next — and do not present the engine's internal stage names or agent role names to the owner as the explanation of where the work stands unless the owner asks for them.
- **FR-8**: The plain wording never states anything that differs from the state at that moment: it does not present a stage, task, working agent or release as current when the state says otherwise, and it does not promise a next step that the state does not hold.
- **FR-9**: Where the project's own guidance and documentation describe how the chat agent answers about the current state of the work, they describe this accurate and plain-language behaviour; their correctness is established by reading them.
- **FR-10**: The behaviour is proven in a real interactive session of the engine's own interactive surface, driven end to end, covering a question asked while a release has been chosen and planning is under way, a question asked while a task is being worked on at a concrete stage, and a question asked when no work is in progress.
- **FR-11**: The existing declared end-to-end scenarios that verify the state given to the chat agent keep verifying it after this change and fail when it regresses; no such scenario is weakened, dropped, skipped or emptied to let the change pass.

## User Stories

- As the owner, I want the chat agent to tell me about the release that has just been chosen and is being planned, so that I am not told nothing is happening while work is under way.
- As the owner, I want its answer to name the current task, the concrete stage it is at and what the agent is doing right now, so that I know exactly where the work stands at any moment.
- As the owner, I want its answer to list the later releases that are actually on the roadmap, so that I can plan what comes next from a truthful picture.
- As the owner, I want its words to be plain, so that I understand the answer without knowing the engine's internal vocabulary.

## Acceptance Criteria

- **AC-1**: A question about the state asked while a release has been chosen and its planning is under way is answered with that release named and planning under way; an answer stating that no release is in progress in that situation fails the check.
- **AC-2**: At each stage of a release — planning, work on its tasks, verification, audit and finalization — the stage reported in the answer is the stage the release actually holds at the moment of the answer, and after a stage change the next answer reports the new stage.
- **AC-3**: The answer names the current task and the concrete stage it is at, the next answer reports the next stage after the task moves, and when no task is in progress the answer says so plainly.
- **AC-4**: The answer names the agent working at the moment and what it is doing at every stage, names the new agent once another takes over, and names no agent or activity that is not occurring.
- **AC-5**: The answer lists the later releases in recorded order from the roadmap as it stands at that moment; with no roadmap recorded or an empty roadmap it says so and names no entry; after the roadmap is edited the next answer shows the edit.
- **AC-6**: A change of release, stage, task, working agent or roadmap made between two questions is visible in the second answer without any restart.
- **AC-7**: Answering a question about the state leaves the records of the release, the tasks and the roadmap unchanged.
- **AC-8**: Review of the answers and of the guidance given to the chat agent shows the state described in ordinary product language about what is happening, what has happened and what comes next, with internal stage names and agent role names not used as the explanation of where the work stands.
- **AC-9**: Review shows the plain wording contradicts nothing in the state: no work presented as finished while it is under way, no working agent claimed when none is working, no next step promised that the state does not hold.
- **AC-10**: Review of the project guidance and documentation that describe what the chat agent says about the current state shows they describe this accurate and plain-language behaviour.
- **AC-11**: In a real interactive session, a question about the state asked while a release has been chosen and planning is under way is answered with that release named and planning under way, and a question asked while a task is being worked on names the task, its concrete stage and what the working agent is doing, matching the state at that moment.
- **AC-12**: The real-session check fails when the chat agent again answers that no release is in progress while one is being planned, or when any of its state answers stops matching the state at the moment it is given.

## Work Packages

### 1. Truthful live state of the running release and task
- When a release has been chosen and its planning is under way, an answer about the current state names that release and states that planning is under way, even though no plan and no task for it has been recorded yet; in that situation the answer is never that no release is in progress.
- The stage reported for the current release is the stage the release is actually at at the moment of the answer, covering every stage from planning through the work on its tasks, verification, release audit and finalization, and each change of stage is reflected in the next answer.
- The answer names the current task and the concrete stage that task is at right now — what is being done with it — follows the task as it moves from one stage to the next, and says plainly when no task is in progress.
- The answer states which agent is working at the moment and what it is doing, at every stage of the work, and states the new working agent and its activity once another agent takes over; it never names an agent or an activity that is not occurring.
- A question about the state asked while a release has been chosen and its planning is under way is answered with that release named and planning under way; an answer stating that no release is in progress in that situation fails the check.
- At each stage of a release — planning, work on its tasks, verification, audit and finalization — the stage reported in the answer is the stage the release actually holds at the moment of the answer, and after a stage change the next answer reports the new stage.
- The answer names the current task and the concrete stage it is at, the next answer reports the next stage after the task moves, and when no task is in progress the answer says so plainly.
- The answer names the agent working at the moment and what it is doing at every stage, names the new agent once another takes over, and names no agent or activity that is not occurring.

### 2. Roadmap, freshness and read-only answers
- The answer reports the later releases that are on the roadmap as it stands at that moment, in recorded order; when no roadmap is recorded or it holds no entries the answer says so plainly and names no entry; an edit of the roadmap is reflected in the next answer.
- Every answer about the state is built from the state of the work at the moment the answer is given, so a change of release, stage, task, working agent or roadmap shows up in the next answer without a restart, and answering a question leaves the records of the release, the tasks and the roadmap unchanged.
- The answer lists the later releases in recorded order from the roadmap as it stands at that moment; with no roadmap recorded or an empty roadmap it says so and names no entry; after the roadmap is edited the next answer shows the edit.
- A change of release, stage, task, working agent or roadmap made between two questions is visible in the second answer without any restart.
- Answering a question about the state leaves the records of the release, the tasks and the roadmap unchanged.

### 3. Plain-language answers that contradict nothing
- Answers about the state describe the work in ordinary product language — what is happening now, what has already happened and what comes next — and do not present the engine's internal stage names or agent role names to the owner as the explanation of where the work stands unless the owner asks for them.
- The plain wording never states anything that differs from the state at that moment: it does not present a stage, task, working agent or release as current when the state says otherwise, and it does not promise a next step that the state does not hold.
- Where the project's own guidance and documentation describe how the chat agent answers about the current state of the work, they describe this accurate and plain-language behaviour; their correctness is established by reading them.
- Review of the answers and of the guidance given to the chat agent shows the state described in ordinary product language about what is happening, what has happened and what comes next, with internal stage names and agent role names not used as the explanation of where the work stands.
- Review shows the plain wording contradicts nothing in the state: no work presented as finished while it is under way, no working agent claimed when none is working, no next step promised that the state does not hold.
- Review of the project guidance and documentation that describe what the chat agent says about the current state shows they describe this accurate and plain-language behaviour.

### 4. Proof in a real interactive session
- The behaviour is proven in a real interactive session of the engine's own interactive surface, driven end to end, covering a question asked while a release has been chosen and planning is under way, a question asked while a task is being worked on at a concrete stage, and a question asked when no work is in progress.
- The existing declared end-to-end scenarios that verify the state given to the chat agent keep verifying it after this change and fail when it regresses; no such scenario is weakened, dropped, skipped or emptied to let the change pass.
- In a real interactive session, a question about the state asked while a release has been chosen and planning is under way is answered with that release named and planning under way, and a question asked while a task is being worked on names the task, its concrete stage and what the working agent is doing, matching the state at that moment.
- The real-session check fails when the chat agent again answers that no release is in progress while one is being planned, or when any of its state answers stops matching the state at the moment it is given.

## End-to-end Scope

—

## Scope Boundaries

- The live state the chat agent answers from: the release that has been chosen and is being planned, the release stage through every stage of the work, the current task and its concrete stage, the agent working at the moment and the activity it is performing, and the roadmap.
- The wording the chat agent uses when it answers about the current state.
- The real interactive session proof of these answers, including the answer given while a release is being planned.
- Changing the stages, agents, gates or release policy of the work itself; this task makes the reporting of them truthful, not different.
- Changing the client's screen, its state block, its rendering or any other client behaviour.
- Adding new actions the chat agent can perform on the work; only the accuracy and the wording of its answers change.
- Re-opening the already delivered terminal-responsiveness and typing-latency requirements.
- Introducing a new work stage, gate, agent or record of the process.

## Risks

- Accuracy and plainness are partly properties of model output: even with a truthful state and correct guidance, a model can fall back on internal vocabulary, so a wording regression can reappear without any code change; reading the guidance and the real-session check are the guard.
- Reporting which agent is working and what it is doing depends on the engine recording its own activity as it happens; a stage that records no activity would leave the answer with no working agent at that moment.
- The concrete stage vocabulary for tasks and releases must be the same one the client shows in this release; divergence would make the chat agent's answer disagree with what the screen shows.
- Existing end-to-end scenarios assert the exact wording of the state given to the chat agent; changing that wording can break them, and weakening their assertions to make the change pass would remove the protection they provide today.
- A release is recorded only once its plan is written, so the answer during planning must read the live state of work in progress rather than infer a release from the roadmap or from the previous conversation.

## Open Questions

- None.

## Assumptions

- The chat agent's answer is produced by the configured language model from the state and guidance the engine gives it; this task owns the truthfulness of that state and that guidance, the model produces the final phrasing, and reading the answers is the check for plainness.
- Plain language means words describing what is happening, what has already happened and what comes next, without the engine's internal stage and role vocabulary used as the explanation.
- The release that has been chosen and is being planned is identifiable from the live state the engine already holds while work is in progress, without introducing a new record of the process.
- The real interactive session used as proof is the engine's own interactive surface; the terminal client's own surface is proven by the client work of the same release.
- Project guidance and documentation that describe what the chat agent says about the current state are brought in line within this change and are checked by reading them.

## Related Documents

- docs/program/decisions.md
- docs/program/state.md
- docs/prompts.md

## Revision History

- 1.0.0 — 2026-12-27 — Initial specification for the chat agent's live, plain-language answers about the current work state, including planning-time release reporting and the real-session proof.
- 1.1.0 — 2026-12-27 — Requirements and acceptance regrouped into four cohesive work packages of at most four acceptance criteria each; implementation detail removed from requirements, acceptance, constraints, goals, user stories, risks and assumptions; end-to-end declaration narrowed to the existing named scenarios this change affects.
- 1.2.0 — 2026-12-27 — Every work package carries its title.
- 1.3.0 — 2026-12-27 — Repository wording removed from the constraints and from the assumptions; behaviour remains stated as live state and observable answers only.
