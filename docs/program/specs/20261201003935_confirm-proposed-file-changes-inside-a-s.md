# Task Spec: Confirm proposed file changes inside a session

## Document Information

| Field | Value |
|-------|-------|
| Feature | Confirm proposed file changes inside a session |
| Project | — |
| Task | `20261201003935_confirm-proposed-file-changes-inside-a-s` |
| Plan | `20261201001510_forgel-code-interactive-agent-environmen` |
| Repository | `main` |
| Status | Specification |
| Version | 1.0.0 |
| Created | 2026-12-01T00:39:35+00:00 |
| Source | Plan `20261201001510_forgel-code-interactive-agent-environmen` |
| Author | Forgel requirements writer |

## Research

—

## Overview

A run currently changes the project's files whenever the agent decides to, with no reviewable step between that decision and the change existing in the project. An interactive session therefore has nothing to offer but an already-applied side effect: the owner cannot look at a change before it lands, and cannot stop it.

**Outcome:** When a session proposes changes to files, each proposed change is presented in the session as a reviewable proposal showing the affected file and the content that would be added and removed, the run waits visibly for a decision, and the change is applied only after the owner approves it inside that same session; a rejection leaves the file exactly as it was and the agent continues from the file's real state, carrying the owner's remark.

## Product Intent

Forgel Code must be an interactive agent environment of Claude Code level over the Forgel engine. Confirmation of proposed file changes inside the session is one of the behaviours the owner named as part of that level: the owner sees what the agent is about to change and approves or rejects it before it is applied, instead of discovering an already-applied edit.

## User Experience

While working in one continuous session the owner sees a proposed file change arrive with the affected file and the added and removed content, the run visibly waits for a decision, and the owner answers approve or reject in the same session without leaving it. On approval the file takes on exactly the approved content and the work continues. On rejection the file stays exactly as it was, the owner's remark reaches the agent, and the work continues from the unchanged file. The session afterwards lists the decisions with who made them and when. If the owner closes the session with a proposal still open, the work does not go ahead behind their back: it waits, and the proposal is there to decide when they return.

## Roadmap

—

## Goals

- A file change the agent proposes is reviewable before it exists in the project.
- The owner approves or rejects a proposed change inside the same session and sees the result.
- The agent continues from the file's real state after the decision, including the owner's remark on rejection.
- Unattended runs keep advancing without waiting for a person, and their record says the change was applied without confirmation.

## Non-Goals

- Rendering the proposal, the diff or the decision on the separate client's screen
- Changing the staging, production, jurisdiction or compliance approval gates
- Changing independent QA, independent review or task acceptance
- Changing the post-release change proposals a finished project emits
- Changing which actions the agent may perform or where it may perform them
- Delivering documentation as this task's result

## User Decisions

| ID | Decision | Source |
|----|----------|--------|
| — | The client is a thin view over the engine: model access, the sandbox, independent QA, review and release approval stay in the engine, and submitting work, reading a task's state and recording a person's decision are the engine's own operations. | User decision log D-002, 2026-11-16 |
| — | The parameterized engine command line stays in the engine and is the single entry point the separate client uses; the client replaces only the interactive chat mode. | User decision log D-003 and D-007, 2026-11-16 |
| — | The engine may be changed in this release where the Claude Code-level behaviour cannot be produced without it. | Owner in conversation, 2026-11-30 |
| — | The release is delivered as an ordered set of tasks in the engine first and the client on top, because each engine capability is one cohesive change a developer can test alone. | Milestone plan notes for this release |

## Functional Requirements

- **FR-1**: During a run attended by an owner, before any change the agent makes to the project's files takes effect, that change is presented in the session as a pending proposal naming the affected file and showing the content that would be added and removed.
- **FR-2**: Every pending proposal appears in the session at the moment it is proposed, in the order the agent proposed it, and the session states that the run is waiting for a decision on it.
- **FR-3**: The session shows which proposals are still awaiting a decision, so an owner who returns to a session sees what is waiting.
- **FR-4**: The owner approves or rejects a pending proposal from inside the same session, without leaving it and without a separate surface being needed for that decision.
- **FR-5**: An approved proposal applies exactly the change it displayed and nothing else, so the affected file afterwards holds the approved content.
- **FR-6**: A rejected proposal applies no part of the change, so the affected file afterwards is exactly as it was before the proposal.
- **FR-7**: The decision is conveyed to the agent as the outcome of its proposed change, so it continues from the file's real state, and a rejection carries the owner's remark to the agent when one was given.
- **FR-8**: Every decision is recorded for the run with the approving or rejecting owner and the moment, and that record stays readable after the session ends, together with whether the change was applied.
- **FR-9**: A proposal accepts one decision: a later decision on the same proposal leaves the earlier decision in force and the session says the proposal has already been decided.
- **FR-10**: While a proposal awaits a decision, nothing from it takes effect and the run does not finish; the run advances only once the decision is recorded, and a session that ends with a proposal open leaves the run held with that proposal still awaiting a decision.
- **FR-11**: When nobody is attended to the run, the engine does not stall: the change is applied and the run's record states that it was applied without an owner's confirmation.
- **FR-12**: When an approval arrives but the change can no longer be applied to the file as displayed, nothing is partially applied, the session states that the approval could not be applied, and the agent is told so instead of being told the change landed.

## User Stories

- As the owner of a session, I want to see a file change the agent intends to make before it happens, with what would be added and removed, so that nothing lands in my project that I have not looked at.
- As the owner of a session, I want to approve or reject a proposed change in the same session, so that I never have to leave the conversation to guard my files.
- As the owner of a session, I want my rejection and its remark to reach the agent, so that the work continues from the file as it really is rather than from a change I refused.
- As the owner of a repository, I want unattended work to keep advancing, so that the engine's own queue does not stop because no session is open.

## Acceptance Criteria

- **AC-1**: In a fresh attended session where the agent proposes a change to an existing file, the proposal is visible while the run is waiting, names the file and shows the added and removed content, and the file is unchanged at that moment.
- **AC-2**: Two or more proposals made in one answer appear in the session in the order they were proposed and are individually identifiable as awaiting a decision.
- **AC-3**: Approving a pending proposal makes the affected file hold the approved content and the run proceeds past that proposal.
- **AC-4**: Rejecting a pending proposal leaves the affected file exactly as it was and the run proceeds with the rejection conveyed to the agent.
- **AC-5**: After a session has had a proposal approved and another rejected, the run's record lists each decision with the owner and the moment, and states whether the change was applied.
- **AC-6**: Deciding a proposal that was already decided leaves the earlier decision in force and the session states that it has already been decided.
- **AC-7**: A run with nobody attended applies the proposed change and its record states that it was applied without an owner's confirmation.
- **AC-8**: An approval that can no longer be applied to the file as displayed leaves the file untouched, and the session and the agent are told that the change did not land.
- **AC-9**: A session ended with a proposal awaiting a decision leaves the run held, and a later session can show that proposal and decide it.

## Work Packages

### 1. A change is reviewable before it takes effect
- During a run attended by an owner, before any change the agent makes to the project's files takes effect, that change is presented in the session as a pending proposal naming the affected file and showing the content that would be added and removed.
- Every pending proposal appears in the session at the moment it is proposed, in the order the agent proposed it, and the session states that the run is waiting for a decision on it.
- The session shows which proposals are still awaiting a decision, so an owner who returns to a session sees what is waiting.
- While a proposal awaits a decision, nothing from it takes effect and the run does not finish; the run advances only once the decision is recorded, and a session that ends with a proposal open leaves the run held with that proposal still awaiting a decision.
- In a fresh attended session where the agent proposes a change to an existing file, the proposal is visible while the run is waiting, names the file and shows the added and removed content, and the file is unchanged at that moment.
- Two or more proposals made in one answer appear in the session in the order they were proposed and are individually identifiable as awaiting a decision.
- A session ended with a proposal awaiting a decision leaves the run held, and a later session can show that proposal and decide it.

### 2. The decision is taken inside the session and reaches the agent
- The owner approves or rejects a pending proposal from inside the same session, without leaving it and without a separate surface being needed for that decision.
- An approved proposal applies exactly the change it displayed and nothing else, so the affected file afterwards holds the approved content.
- A rejected proposal applies no part of the change, so the affected file afterwards is exactly as it was before the proposal.
- The decision is conveyed to the agent as the outcome of its proposed change, so it continues from the file's real state, and a rejection carries the owner's remark to the agent when one was given.
- Approving a pending proposal makes the affected file hold the approved content and the run proceeds past that proposal.
- Rejecting a pending proposal leaves the affected file exactly as it was and the run proceeds with the rejection conveyed to the agent.

### 3. Decisions are recorded and taken once
- Every decision is recorded for the run with the approving or rejecting owner and the moment, and that record stays readable after the session ends, together with whether the change was applied.
- A proposal accepts one decision: a later decision on the same proposal leaves the earlier decision in force and the session says the proposal has already been decided.
- After a session has had a proposal approved and another rejected, the run's record lists each decision with the owner and the moment, and states whether the change was applied.
- Deciding a proposal that was already decided leaves the earlier decision in force and the session states that it has already been decided.

### 4. Unattended runs advance and approvals that no longer apply do not land
- When nobody is attended to the run, the engine does not stall: the change is applied and the run's record states that it was applied without an owner's confirmation.
- When an approval arrives but the change can no longer be applied to the file as displayed, nothing is partially applied, the session states that the approval could not be applied, and the agent is told so instead of being told the change landed.
- A run with nobody attended applies the proposed change and its record states that it was applied without an owner's confirmation.
- An approval that can no longer be applied to the file as displayed leaves the file untouched, and the session and the agent are told that the change did not land.

## Scope Boundaries

- A change the agent proposes to the project's files during an attended run becomes a pending proposal presented in the session before it is applied
- The proposal names the affected file and shows the content that would be added and removed
- Pending proposals are visible in the session as they are proposed, in the order proposed, together with the fact that the run is waiting
- The owner approves or rejects a pending proposal from inside the same session
- Approval applies exactly the approved change; rejection applies no part of it
- The decision is conveyed to the agent as the outcome of its proposed change, carrying the owner's remark on rejection
- Each decision is recorded for the run with who decided and when, and stays readable afterwards
- A proposal is decided once; a later decision does not replace the earlier one
- A run with nobody attended never stalls on a proposal: the change is applied and the run's record says it was applied without a confirmation
- A pending proposal survives the session ending, so a later session can show and decide it
- Rendering the proposal, the diff or the decision on the separate client's screen
- Changing the staging, production, jurisdiction or compliance approval gates
- Changing independent QA, independent review or task acceptance
- Changing the post-release change proposals a finished project emits
- Changing which actions the agent may perform or where it may perform them
- Delivering documentation as this task's result

## Risks

- If the confirmation step holds unattended work, the engine's own queue stops progressing; the requirement that an unattended run applies its change and records that it did so is what keeps the flow moving and must not be dropped.
- A proposal that outlives its session and is never decided leaves the run held indefinitely; the owner must be able to see it and decide it later, otherwise the work stalls with no visible cause.
- An approval arriving after the file has moved on risks a half-applied change; without the requirement that nothing is partially applied, a mixed file could go unnoticed.
- Presenting every file change can make one answer with many changes unreadable; the ordering and individual identifiability of proposals carry that risk.
- The engine currently applies a file change as part of performing the agent's action, so this step changes long-standing behaviour, and the existing run, record and unattended behaviour must keep holding alongside it.

## Open Questions

- None.

## Assumptions

- Every file-changing action of the agent in an attended run is proposed, whether it creates, modifies or removes content, and no file-changing action takes effect ahead of its decision.
- An owner is attended when a session is open and able to answer; the absence of an open session is what makes a run unattended, and the record states which of the two a given change went through.
- The remark an owner gives on rejection is optional; when it is absent the agent is told only that the change was rejected.
- A proposal holds one decision and a rejection is final for it, rather than leaving it open for a later approval.
- Live presentation of proposals builds on a session that already shows an answer as it arrives and reports the actions performed, so a session without that is outside this change.
- Similarity to Claude Code means the described behaviour and interaction, not a reproduction of another product's wording or layout.

## Related Documents

- docs/engine-behaviour.md
- CHANGELOG.md
- AGENTS.md
- FORGEL.md

## Revision History

- 1.0.0 — 2026-11-30 — Initial specification of in-session confirmation of proposed file changes.
- 1.1.0 — 2026-11-30 — Grouped requirements and acceptance into work packages, added the acceptance for an approval that can no longer be applied, and removed implementation detail from every section.
- 1.2.0 — 2026-11-30 — Work packages carry their requirement and acceptance indices under the package's own lists.
