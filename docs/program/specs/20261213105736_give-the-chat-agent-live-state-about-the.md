# Task Spec: Give the chat agent live state about the running work

## Document Information

| Field | Value |
|-------|-------|
| Feature | Give the chat agent live state about the running work |
| Project | — |
| Task | `20261213105736_give-the-chat-agent-live-state-about-the` |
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

The chat agent can talk about the running work only from what it remembers of the conversation, so an owner who asks where the work stands gets an assumed answer instead of the roadmap, the stage of the current release, the stage of the current task and the order in which control passes between agents. Without that live view the chat channel cannot become the operative channel the owner asked for, and every later request the owner makes would be decided blind.

**Outcome:** When this change is done, every answer the chat agent gives about the running work is built from the work state of that moment: the roadmap of later releases with the functionality each covers, the current release and the stage it is actually at, the current task and the stage it is actually at (or the plain statement that no task is running), and the order in which control passes between agents as the project currently records it. A change in any of these appears in the next answer, and asking where the work stands changes nothing in the running work.

## Product Intent

In parallel with sizing requests into a living roadmap, the chat agent must become an operative channel over the running work: the owner asks where the work stands and gets a true answer about the roadmap, the release, the task and the control flow. This task delivers that true answer; the requests the owner may make and the non-interrupting delivery of an owner message while work runs are delivered by their own tasks of the same roadmap.

## User Experience

While the release runs the owner types: where are we. The reply names the current release and the stage it is at, the task in progress and the stage it is at, and the releases that follow with the functionality each covers; when nothing is running it says so. The owner asks what happens after the current stage and who owns it and gets the answer the project's own process describes. The owner asks again after something moved and the answer reflects the new state; the running work was never disturbed by the question.

## Roadmap

—

## Goals

- Every answer about running work is built from the work state of the moment: the roadmap, the current release and its stage, the current task and its stage, and the flow of control.
- The roadmap of later releases and the functionality each covers is visible in answers and follows the owner's edits.
- Questions about how work moves between stages and who owns each are answered from the process the project currently records.
- Asking where the work stands is free: it changes nothing and interrupts nothing.

## Non-Goals

- Acting on the owner's requests while work runs — cancelling a task, changing a task's requirements, replanning a release, stopping a release, changing the roadmap — is delivered by its own task of the same roadmap, not here.
- Delivering an owner message on the next iteration of the main loop without interrupting the running iteration is delivered by its own task of the same roadmap, not here.
- The volume estimate that decides one release or a split, the recording of later releases on the roadmap, and making the planner and the auditor account for the bounded volume of one release are delivered by their own tasks of the same roadmap, not here.
- The proof of the whole roadmap behaviour in one real interactive session against the real engine is delivered by its own task and is not claimed here.
- The agent question mechanism, the client's project modes, the command surface and the terminal behaviour already recorded stay as they are and are neither narrowed nor replaced.
- Release versions and tags are unchanged and are never assigned by this change.

## User Decisions

| ID | Decision | Source |
|----|----------|--------|
| — | D-056: Only the first release of a split request is handed to the planner; every later release is recorded on the roadmap with its own set of functionality. | Owner message, item 1 — recorded in the project's decision log and product description |
| — | D-058: The roadmap is living: the owner can later add to it, remove from it, change items and move them from one release to another. | Owner message, item 1 — recorded in the project's decision log and product description |
| — | D-059: The chat agent has access to the roadmap as an operative working tool. | Owner message, item 1 — recorded in the project's decision log and product description |
| — | D-060: At any moment during a release the owner can ask for the current status and request any changes. | Owner message, item 2 — recorded in the project's decision log and product description |
| — | D-062: The chat agent has access to the roadmap, the current release and its current stage, the current task and its stage, and the runtime's control flow, and answers any question about them. | Owner message, item 2 — recorded in the project's decision log and product description |
| — | D-119: The project keeps one binding product description that holds the product decisions and an optional roadmap; it reaches the working agents and no agent may rewrite, narrow or remove an existing decision. | Project instruction file, product decision D-119 |

## Functional Requirements

- **FR-1**: Live work state: whenever the chat agent answers about running work, the roadmap of that line of work is available to it, with every later release and the functionality each covers.
- **FR-2**: Live work state: the current release and the stage that release is actually at are available to the chat agent.
- **FR-3**: Live work state: the current task of that release and the stage that task is actually at are available to the chat agent, and it is told when no task is running.
- **FR-4**: Live work state: the order in which control passes between agents is available to the chat agent, taken from the process the project currently records, and questions about the current stage, the next stage and the owner of each are answered from it.
- **FR-5**: Live work state: the state an answer is built from is the state of the work at the moment of the answer, so a change of the release stage, the task stage, the current task or the roadmap appears in the next answer without the running work being restarted or interrupted.
- **FR-6**: Live work state: reading the work state to answer changes nothing in the work — the current release, the current task and their stages remain as they were.
- **FR-7**: Roadmap answers: an answer about where the work stands names the later releases of the roadmap in their order, each with the functionality it covers.
- **FR-8**: Roadmap answers: an answer reports the roadmap as it is at the moment of the answer, including functionality the owner has added, removed, changed or moved between releases.
- **FR-9**: Roadmap answers: when the current line of work has no later release, the answer says that the work is a single release and names no later release.
- **FR-10**: Truthful answers: an answer never reports a release, a stage, a task or a roadmap item that the work does not have at the moment of the answer.
- **FR-11**: Truthful answers: when the recorded work state cannot answer a question, the answer states that this information is not available instead of presenting an assumed value.

## User Stories

- As the owner, I want to ask where the work stands at any moment and be told the actual release stage, task stage and roadmap so that I never have to guess.
- As the owner, I want answers that name the later releases and the functionality each covers so that I can see what comes after the current release without reading the documents myself.
- As the owner, I want to ask how work moves between stages and who owns each so that I understand what happens next and whom a request will reach.
- As the owner, I want my question to cost the running work nothing so that asking never wastes the step in progress.

## Acceptance Criteria

- **AC-1**: Live work state: while a release is in progress, a question about where the work stands is answered with the current release and its actual stage, the current task and its actual stage, and the roadmap of the later releases — judged by the project's own behaviour verification.
- **AC-2**: Live work state: when no task is running, the answer states that no task is in progress and names neither a task nor a task stage — judged by the project's own behaviour verification.
- **AC-3**: Live work state: after the release stage, the task stage or the current task changes, the next answer reports the new state and not the earlier one — judged by the project's own behaviour verification.
- **AC-4**: Live work state: a question about how work moves between stages is answered with the current stage, the next stage and the owner of each, matching the process the project currently records — judged by the project's own behaviour verification.
- **AC-5**: Roadmap answers: an answer about where the work stands names the later releases in their order, each with the functionality it covers — judged by the project's own behaviour verification.
- **AC-6**: Roadmap answers: after functionality is added to the roadmap, removed from it, changed on it or moved between later releases, the next answer reports the changed roadmap — judged by the project's own behaviour verification.
- **AC-7**: Roadmap answers: for a line of work with no later release, the answer states that there are no later releases and names none — judged by the project's own behaviour verification.
- **AC-8**: Truthful answers: an answer contains no release, stage, task or roadmap item that the work does not have at the moment of the answer — judged by review.
- **AC-9**: Truthful answers: when the work state cannot answer a question, the answer says the information is not available rather than an assumed value — judged by review.
- **AC-10**: Truthful answers: asking where the work stands leaves the current release, the current task and their stages unchanged — judged by the project's own behaviour verification.

## Work Packages

### 1. Live state of the running work
- Live work state: whenever the chat agent answers about running work, the roadmap of that line of work is available to it, with every later release and the functionality each covers.
- Live work state: the current release and the stage that release is actually at are available to the chat agent.
- Live work state: the current task of that release and the stage that task is actually at are available to the chat agent, and it is told when no task is running.
- Live work state: the order in which control passes between agents is available to the chat agent, taken from the process the project currently records, and questions about the current stage, the next stage and the owner of each are answered from it.
- Live work state: the state an answer is built from is the state of the work at the moment of the answer, so a change of the release stage, the task stage, the current task or the roadmap appears in the next answer without the running work being restarted or interrupted.
- Live work state: while a release is in progress, a question about where the work stands is answered with the current release and its actual stage, the current task and its actual stage, and the roadmap of the later releases — judged by the project's own behaviour verification.
- Live work state: when no task is running, the answer states that no task is in progress and names neither a task nor a task stage — judged by the project's own behaviour verification.
- Live work state: after the release stage, the task stage or the current task changes, the next answer reports the new state and not the earlier one — judged by the project's own behaviour verification.
- Live work state: a question about how work moves between stages is answered with the current stage, the next stage and the owner of each, matching the process the project currently records — judged by the project's own behaviour verification.

### 2. The roadmap as answers report it
- Roadmap answers: an answer about where the work stands names the later releases of the roadmap in their order, each with the functionality it covers.
- Roadmap answers: an answer reports the roadmap as it is at the moment of the answer, including functionality the owner has added, removed, changed or moved between releases.
- Roadmap answers: when the current line of work has no later release, the answer says that the work is a single release and names no later release.
- Roadmap answers: an answer about where the work stands names the later releases in their order, each with the functionality it covers — judged by the project's own behaviour verification.
- Roadmap answers: after functionality is added to the roadmap, removed from it, changed on it or moved between later releases, the next answer reports the changed roadmap — judged by the project's own behaviour verification.
- Roadmap answers: for a line of work with no later release, the answer states that there are no later releases and names none — judged by the project's own behaviour verification.

### 3. Answers that stay true and cost the work nothing
- Live work state: reading the work state to answer changes nothing in the work — the current release, the current task and their stages remain as they were.
- Truthful answers: an answer never reports a release, a stage, a task or a roadmap item that the work does not have at the moment of the answer.
- Truthful answers: when the recorded work state cannot answer a question, the answer states that this information is not available instead of presenting an assumed value.
- Truthful answers: an answer contains no release, stage, task or roadmap item that the work does not have at the moment of the answer — judged by review.
- Truthful answers: when the work state cannot answer a question, the answer says the information is not available rather than an assumed value — judged by review.
- Truthful answers: asking where the work stands leaves the current release, the current task and their stages unchanged — judged by the project's own behaviour verification.

## End-to-end Scope

—

## Scope Boundaries

- The roadmap of the current line of work, with every later release and the functionality each covers, is available to the chat agent whenever it answers about running work.
- The current release and the stage it is actually at are available to the chat agent.
- The current task and the stage it is actually at are available to the chat agent, including the plain fact that no task is running.
- The order in which control passes between agents is available to the chat agent from the process the project currently records, so questions about the current stage, the next stage and the owner of each can be answered.
- An answer reflects the work state at the moment it is given, including changes to the release stage, the task stage, the current task and the roadmap.
- An answer states plainly when the work has no later release, when no task is running, or when the recorded state cannot answer the question.
- Acting on the owner's requests while work runs — cancelling a task, changing a task's requirements, replanning a release, stopping a release, changing the roadmap — is delivered by its own task of the same roadmap, not here.
- Delivering an owner message on the next iteration of the main loop without interrupting the running iteration is delivered by its own task of the same roadmap, not here.
- The volume estimate that decides one release or a split, the recording of later releases on the roadmap, and making the planner and the auditor account for the bounded volume of one release are delivered by their own tasks of the same roadmap, not here.
- The proof of the whole roadmap behaviour in one real interactive session against the real engine is delivered by its own task and is not claimed here.
- The agent question mechanism, the client's project modes, the command surface and the terminal behaviour already recorded stay as they are and are neither narrowed nor replaced.
- Release versions and tags are unchanged and are never assigned by this change.

## Risks

- An answer built from state captured when the session started lags reality, which is precisely the defect this change removes.
- The roadmap the chat agent answers from drifting away from the roadmap in the binding product description would make answers untrue.
- Answers about the flow of control produced from memory of the process rather than from the recorded process become wrong as soon as a stage, an owner or a gate changes.
- Declaring no end-to-end verification here is honest only while the dedicated real interactive proof task of this roadmap stays in the plan; if that task is dropped, these answers are never proven on the product surface.
- The work state is shared with the work in progress, so a poorly bounded change can disturb the running iteration and contradict the rule that an owner message never cuts an iteration short.
- A truthful answer is only as good as the recorded state; an inconsistently recorded roadmap or stage will be reported faithfully as an inconsistency the owner cannot act on.

## Open Questions

- None.

## Assumptions

- What the owner means by where the work stands is the roadmap, the current release and its stage, the current task and its stage, and the flow of control; other questions belong to other surfaces.
- When no release and no task are in progress, the answer says that no work is in progress rather than showing the last known state.
- The chat agent answers with the stage names the project's process description uses, so the owner and the agent talk about the same stages.
- An absent piece of state — no later release, no running task, no recorded roadmap — is reported plainly and without refusing to answer the rest of the question.
- A line of work that was never split simply has no later releases, and that is what the answer must say.
- The only genuinely external call in this behaviour is the language model call the chat agent composes its answers through; that call may be substituted while the behaviour is verified, and everything else runs as in production.
- The proof that these answers are correct in a real interactive session against the real engine is the dedicated proof task of the same roadmap, so this change is judged on the state an answer is built from and not on the product surface.

## Related Documents

- docs/program/decisions.md
- docs/program/state.md

## Revision History

- 1.0.0 — 2026-12-13 — Initial specification for giving the chat agent live state about the running work.
- 1.0.1 — 2026-12-13 — Grouped requirements and acceptance into three cohesive work packages and removed implementation detail from the behavioural sections.
- 1.0.2 — 2026-12-13 — Titled each work package and kept requirements and acceptance consistent with the recorded decisions.
