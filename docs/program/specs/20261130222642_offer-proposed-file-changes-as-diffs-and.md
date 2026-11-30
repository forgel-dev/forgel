# Task Spec: Offer proposed file changes as diffs and take the decision inside the session

## Document Information

| Field | Value |
|-------|-------|
| Feature | Offer proposed file changes as diffs and take the decision inside the session |
| Project | — |
| Task | `20261130222642_offer-proposed-file-changes-as-diffs-and` |
| Plan | `20261130220006_forgel-code-interactive-agent-environmen` |
| Repository | `main` |
| Status | Specification |
| Version | 1.0.0 |
| Created | 2026-11-30T22:26:42+00:00 |
| Source | Plan `20261130220006_forgel-code-interactive-agent-environmen` |
| Author | Forgel requirements writer |

## Research

—

## Overview

The engine makes its changes to content inside its own sandbox and reports only a finished result. An interactive session therefore never has a moment at which the owner sees what is about to change, and it cannot take a decision about that change: the owner either accepts the result blindly, or the session would have to read project content itself, which a thin client must never do. Without an engine-side statement of the proposed change and an engine-side acceptance of the owner's answer, a session can never behave like an interactive agent environment with reviewable edits; it stays a wrapper that prints results after the fact.

**Outcome:** When the engine proposes a change to content it reports that change as the content added and the content removed before making it, each proposal separately distinguishable, while the work is still in progress. The owner's answer about one particular proposal is passed back to the engine, which makes an approved change, discards a rejected one, keeps the owner's reason available to the work, and never makes a proposed change without an explicit approval. Each answer is recorded once and has a stated outcome. Work that has nobody to answer it keeps behaving exactly as it does today.

## Product Intent

Forgel Code must be a real interactive agent environment over the Forgel engine, functionally comparable to Claude Code by the 20/80 principle, rather than a linear ask-answer console. The engine keeps doing the work — the model, the sandbox, the checks, the review and the release decision stay there — and the session only displays what the engine reports and passes the owner's answer back. This task delivers the engine side of that boundary for proposed changes: a change is shown as the content added and the content removed, and the decision is taken inside the session.

## User Experience

While the agent works, the owner sees each change it is about to make as a comparison in which added and removed content are clearly distinguishable, and sees each one separately when there are several. The owner approves or rejects a particular change inside the session, optionally saying why, and watches the outcome appear: an approved change becomes part of the work and the agent continues from it; a rejected change is not made and the agent knows the reason. Nothing is made behind the owner's back: while the owner says nothing, the work waits. If the session is interrupted and reopened, the undecided change is still there, still undecided, and an answer given later still counts. When nobody is there to answer, changes are made as they are today, with no question that nobody could answer.

## Roadmap

—

## Goals

- Make every proposed change visible as the content added and the content removed before it is made.
- Let the owner answer about one particular proposal inside the session and make the engine honour that answer.
- Guarantee that no proposed change is made without an explicit approval while an unanswered proposal never holds back work that has nobody to answer it.
- Keep the applied or discarded outcome visible and recorded once, and continue the work from it.
- Leave work without an owner, and the engine's other reports, exactly as they behave today.

## Non-Goals

- Drawing the comparison, the dialog or the input on screen, handling keys, colour, markdown rendering and screen layout — that presentation belongs to the companion client change of this release.
- Model access, sandbox execution, independent quality checks, review, release approval and publication, which stay where they are and keep their present behaviour.
- Any automatic approval, answer by timeout, or default that makes a change when no answer was given.
- Merging, resolving conflicting edits, or reconciling concurrent modifications of the same content beyond presenting the proposed change.
- Treating an answer as a repository or release operation, or letting it change anything outside the work item it belongs to.
- Redesigning how the engine is operated today or reshaping its existing reports.
- Making the session change how the agent reasons, plans or writes code.

## User Decisions

| ID | Decision | Source |
|----|----------|--------|
| — | D-002: The client is a thin interface over the engine; it does not call the model, read project content or run checks. Model access, the sandbox, independent quality checks, review and release approval stay in the engine. | User decision log, 2026-11-16 18:31 |
| — | D-003: The engine keeps its base way of being operated directly; the separate client replaces the interactive chat mode. | User decision log, 2026-11-16 18:31 |
| — | D-006: The work happens in order — the engine's machine-readable operations first, then the client repository and the console move, then removal of the replaced chat mode from the engine. | User decision log, 2026-11-16 18:34 |
| — | D-007: The single free-phrase entry point stays in the engine; every operation a client needs is parameterized and may answer with a single machine-readable object, and the active project is an engine-side session with the default key local. | User decision log, 2026-11-16 18:34 |

## Functional Requirements

- **FR-1**: Before a proposed change to content is made, the engine reports the change as the content to be added and the content to be removed, distinguishable from each other when shown as plain characters.
- **FR-2**: Every reported proposal names the content it affects and carries both the content to be added and the content to be removed, so that one answer addresses exactly that proposal and no other.
- **FR-3**: When one answer proposes several changes, each proposal is reported separately and answered separately; an answer about one never makes, discards or alters another.
- **FR-4**: Proposals are reported while the work is still in progress, so that a connected session can show one before the answer that produced it is complete.
- **FR-5**: The engine accepts, about one named proposal, an answer that is either an approval or a rejection, optionally with the owner's reason; an answer about a proposal the engine does not hold is refused with a stated reason and changes nothing.
- **FR-6**: An approved proposal is made and the work continues from the made change; the outcome is reported as applied so the session can show it.
- **FR-7**: A rejected proposal is not made, the affected content stays as it was, the owner's reason is available to the work's next step, and the outcome is reported as discarded so the session can show it.
- **FR-8**: A rejected proposal does not later come back applied: proposing that content again is a new proposal with its own answer.
- **FR-9**: No proposed change is ever made without an explicit approval: silence, a failed step, a lost connection or passing time never becomes an approval, and while no answer is given only the affected work waits.
- **FR-10**: An unanswered proposal survives an interruption or a restart: it is neither made nor lost, it is still reported as awaiting an answer, and an answer given afterwards takes effect as if it had been given earlier.
- **FR-11**: An answer is recorded once; repeating it changes neither the outcome nor the affected content, and a later answer cannot reverse an outcome already recorded.
- **FR-12**: When a proposed change cannot be shown as a readable difference, the engine states so plainly instead of showing an empty or partial difference, and that change is not made without an explicit approval.
- **FR-13**: Work that has nobody to answer it keeps its present behaviour: it makes its changes as it does today, never waits for an answer, and its report carries no undecided proposal.
- **FR-14**: Work that proposes no change reports no proposal and asks for no answer, and the engine's other reports keep their present content and meaning apart from reported proposals and outcomes.

## User Stories

- As the owner, I want to see each change the agent is about to make as the content added and the content removed before it happens, so that I judge the change and not the finished result.
- As the owner, I want to approve or reject one particular change inside the session, so that the agent continues from my answer instead of making everything and asking afterwards.
- As the owner, I want a rejected change to stay unmade and my reason to reach the agent, so that it does not repeat the same edit.
- As the owner, I want an undecided change to still be there after an interruption, so that closing the session is never the same as approving it.
- As the operator of unattended work, I want changes to keep being made without a question nobody can answer, so that the work does not stall.

## Acceptance Criteria

- **AC-1**: A work item that proposes a change reports, before the change is made, the content added and the content removed distinguishable as plain characters; judged by the repository's automated checks.
- **AC-2**: One answer proposing two changes reports two separately named proposals, and approving the first while rejecting the second makes only the first; judged by the repository's automated checks.
- **AC-3**: A proposal is present in the engine's reports while the work is still running, not only after it finishes; judged by review.
- **AC-4**: An approval makes the proposed change, the work continues from it, and the reported outcome states that it was applied; judged by the repository's automated checks.
- **AC-5**: A rejection with a reason leaves the affected content unchanged, reports the outcome as discarded, and makes the reason available to the work's next step; judged by the repository's automated checks.
- **AC-6**: An answer about a proposal the engine does not hold, or about one already answered, is refused with a stated reason and no content changes; judged by the repository's automated checks.
- **AC-7**: With no answer given the proposed change is not made, and no failure, lost connection or passing time produces an approval; judged by the repository's automated checks.
- **AC-8**: After an interruption with a proposal unanswered, the proposal is still reported as awaiting an answer and an answer given afterwards yields the applied or discarded outcome; judged by the repository's automated checks.
- **AC-9**: Repeating the same answer about the same proposal leaves the outcome and the affected content as they were after the first answer; judged by the repository's automated checks.
- **AC-10**: A proposed change with no readable difference is reported as such rather than as an empty or partial difference, and is not made without an explicit approval; judged by the repository's automated checks for the refusal and by review for the statement.
- **AC-11**: Work with nobody to answer it completes its changes without waiting for any answer and produces the same result as before this change; judged by the repository's automated checks.
- **AC-12**: Work that changes no content reports no proposal, asks for no answer, and the engine's other reports are unchanged apart from proposals and outcomes; judged by review.

## Work Packages

### 1. A proposed change is reported before it is made
- Before a proposed change to content is made, the engine reports the change as the content to be added and the content to be removed, distinguishable from each other when shown as plain characters.
- Every reported proposal names the content it affects and carries both the content to be added and the content to be removed, so that one answer addresses exactly that proposal and no other.
- When one answer proposes several changes, each proposal is reported separately and answered separately; an answer about one never makes, discards or alters another.
- Proposals are reported while the work is still in progress, so that a connected session can show one before the answer that produced it is complete.
- A work item that proposes a change reports, before the change is made, the content added and the content removed distinguishable as plain characters; judged by the repository's automated checks.
- One answer proposing two changes reports two separately named proposals, and approving the first while rejecting the second makes only the first; judged by the repository's automated checks.
- A proposal is present in the engine's reports while the work is still running, not only after it finishes; judged by review.

### 2. The owner's answer and its outcome
- The engine accepts, about one named proposal, an answer that is either an approval or a rejection, optionally with the owner's reason; an answer about a proposal the engine does not hold is refused with a stated reason and changes nothing.
- An approved proposal is made and the work continues from the made change; the outcome is reported as applied so the session can show it.
- A rejected proposal is not made, the affected content stays as it was, the owner's reason is available to the work's next step, and the outcome is reported as discarded so the session can show it.
- A rejected proposal does not later come back applied: proposing that content again is a new proposal with its own answer.
- An approval makes the proposed change, the work continues from it, and the reported outcome states that it was applied; judged by the repository's automated checks.
- A rejection with a reason leaves the affected content unchanged, reports the outcome as discarded, and makes the reason available to the work's next step; judged by the repository's automated checks.
- An answer about a proposal the engine does not hold, or about one already answered, is refused with a stated reason and no content changes; judged by the repository's automated checks.

### 3. Nothing is made without an explicit approval
- No proposed change is ever made without an explicit approval: silence, a failed step, a lost connection or passing time never becomes an approval, and while no answer is given only the affected work waits.
- An unanswered proposal survives an interruption or a restart: it is neither made nor lost, it is still reported as awaiting an answer, and an answer given afterwards takes effect as if it had been given earlier.
- An answer is recorded once; repeating it changes neither the outcome nor the affected content, and a later answer cannot reverse an outcome already recorded.
- When a proposed change cannot be shown as a readable difference, the engine states so plainly instead of showing an empty or partial difference, and that change is not made without an explicit approval.
- With no answer given the proposed change is not made, and no failure, lost connection or passing time produces an approval; judged by the repository's automated checks.
- After an interruption with a proposal unanswered, the proposal is still reported as awaiting an answer and an answer given afterwards yields the applied or discarded outcome; judged by the repository's automated checks.
- Repeating the same answer about the same proposal leaves the outcome and the affected content as they were after the first answer; judged by the repository's automated checks.
- A proposed change with no readable difference is reported as such rather than as an empty or partial difference, and is not made without an explicit approval; judged by the repository's automated checks for the refusal and by review for the statement.

### 4. Work with nobody to answer it, and the other reports, stay as they are
- Work that has nobody to answer it keeps its present behaviour: it makes its changes as it does today, never waits for an answer, and its report carries no undecided proposal.
- Work that proposes no change reports no proposal and asks for no answer, and the engine's other reports keep their present content and meaning apart from reported proposals and outcomes.
- Work with nobody to answer it completes its changes without waiting for any answer and produces the same result as before this change; judged by the repository's automated checks.
- Work that changes no content reports no proposal, asks for no answer, and the engine's other reports are unchanged apart from proposals and outcomes; judged by review.

## Scope Boundaries

- Reporting a proposed change as the content added and the content removed, before the change is made.
- Making each proposal separately distinguishable so that an answer addresses exactly one of them.
- Reporting several proposals of one answer separately, each with its own answer.
- Reporting proposals while the work is in progress rather than only after it is complete.
- Accepting an approval or a rejection, with an optional reason, about one named proposal.
- Making an approved proposal and continuing the work from the made change.
- Discarding a rejected proposal, leaving the affected content as it was and making the reason available to the work.
- Reporting the outcome of an answer so the session can show it.
- Never making a proposed change without an explicit approval, and holding the work while none is given.
- Keeping an unanswered proposal visible and undecided across an interruption or a restart, and honouring an answer given later.
- Recording an answer once, so a repeated answer neither makes a change twice nor flips its outcome.
- Stating that no readable difference can be shown when that is the case, instead of showing an empty or partial one.
- Leaving the behaviour of work that has nobody to answer it exactly as it is today.
- Leaving the content and meaning of the engine's existing reports unchanged apart from these additions.
- Drawing the comparison, the dialog or the input on screen, handling keys, colour, markdown rendering and screen layout — that presentation belongs to the companion client change of this release.
- Model access, sandbox execution, independent quality checks, review, release approval and publication, which stay where they are and keep their present behaviour.
- Any automatic approval, answer by timeout, or default that makes a change when no answer was given.
- Merging, resolving conflicting edits, or reconciling concurrent modifications of the same content beyond presenting the proposed change.
- Treating an answer as a repository or release operation, or letting it change anything outside the work item it belongs to.
- Redesigning how the engine is operated today or reshaping its existing reports.
- Making the session change how the agent reasons, plans or writes code.

## Risks

- The release scope states that only the client is rebuilt while this task changes engine behaviour; engine work was ordered first, but the contradiction stands and a release audit may read it as out of scope.
- The value of this task is only visible together with the companion client change that shows the difference and takes the owner's answer; if that change is not accepted, the milestone goal stays unmet even though this task passes.
- The boundary between work with an owner and work without one is the most dangerous part: if work without an owner starts waiting, unattended work stalls; if work with an owner keeps making changes silently, the owner's review is fiction.
- Keeping unanswered proposals beyond the end of a work item may be more than the engine can hold today, which could turn this task into a much larger change than its intent.
- Very large proposals, or content without a readable textual difference, can produce a proposal that is correct and practically unreviewable.
- The reference product's behaviour is known only from the owner's words; no authoritative description of it was available, so a difference in how that product presents and confirms changes would go unnoticed until the milestone review.
- The milestone also promises a live non-serial dialog, full keyboard input, screen composition, markdown rendering, action display and saved history; none of that is delivered or verified here, and their absence is what the owner rejected before.
- If a repeated answer is not handled safely, the owner could see an outcome change after the fact.
- Deciding here that an unanswered proposal may still be answered after its work has stopped may conflict with the way finished work is presented today.

## Open Questions

- The available descriptions of the reference product do not say whether it confirms each change one by one or presents a single decision for a group of changes; this specification decides one change, one answer, and a group answer would be a further change. The milestone review should check that this matches the owner's expectation of that product.

## Assumptions

- An answer has two outcomes, approve and reject; a rejection may carry a reason, an approval needs none. Decided here because the intent names no vocabulary.
- A proposal covers one change to one piece of content, not a group of changes across several pieces.
- Work that has nobody to answer it keeps today's behaviour of making changes without asking; decided here rather than left open.
- Waiting for an answer holds only the affected work item; the rest of the engine's work continues.
- The readable difference in plain characters is the canonical statement of a proposal; how a session colours or lays it out is that session's business.
- The owner's reason reaches the work as context for its next step rather than as a new instruction replacing the request.
- An unanswered proposal is kept beyond the end of a session, so a session can show it again after a restart.
- Content whose change cannot be shown as a readable textual difference is reported as having none rather than forced into one.

## Related Documents

- docs/program/decisions.md
- docs/program/state.md
- PLAN.md
- AGENTS.md
- FORGEL.md

## Revision History

- 1.0.0 — 2026-11-30 — Initial specification: proposed changes reported as the content added and the content removed with an answer taken inside the session, recorded once and honoured, with work that has nobody to answer it unchanged.
- 1.1.0 — 2026-11-30 — Rewritten to group requirements and acceptance into work packages and to state behaviour only.
- 1.2.0 — 2026-11-30 — Every work package now carries a title, and implementation detail was removed from requirements, acceptance, constraints, goals, user stories, risks, assumptions and open questions.
