# Task Spec: Require recorded owner answers for request ambiguities

## Document Information

| Field | Value |
|-------|-------|
| Feature | Require recorded owner answers for request ambiguities |
| Project | — |
| Task | `20261218041153_require-recorded-owner-answers-for-reque` |
| Plan | `20261218040405_split-oversized-audit-diffs-among-review` |
| Repository | `main` |
| Status | Specification |
| Version | 1.0.0 |
| Created | 2026-12-18T04:11:53+00:00 |
| Source | Plan `20261218040405_split-oversized-audit-diffs-among-review` |
| Author | Forgel requirements writer |

## Research

—

## Overview

The owner's request can have more than one plausible reading. Today the planner is told to ask the owner, but a planner question surfaces as a planning failure instead of a recorded owner question that pauses the plan and continues from the owner's answer; and the planning gate and the release audit do not see the recorded questions and answers, so an ambiguity can be closed by the planner's assumption without any check. This task makes ambiguity resolution a recorded owner decision that planning pauses on, that the plan's notes cite, and that the planning gate and the release audit verify against the recorded answers and the owner's real conversation.

**Outcome:** Every ambiguity in the owner's request is either settled by a recorded question and the owner's recorded answer, or is reported as unresolved. A planner question is recorded, pauses the plan, and planning resumes from the owner's recorded answer rather than failing. All recorded questions and answers reach the planning gate and the release audit, plan notes cite the owner's recorded answer for each resolved ambiguity, and both the planning gate and the release audit verify every ambiguity and every owner-attributed decision against recorded answers and the owner's real conversation.

## Product Intent

The owner wants ambiguity resolution to be genuine owner participation: when a request has more than one reading, the system asks the owner through the universal question mechanism and continues from the owner's own answer instead of a planner guessing; and the stages that accept a plan and a release check that no ambiguity was closed by an assumption and no decision was attributed to the owner that the owner never made.

## User Experience

The owner sees a question with ready-made options and the option to type an answer when the request is ambiguous, and no plan appears until the question is answered. After answering, a plan appears for the same request reflecting the answer, without the same question being asked again, and the plan's notes say which owner answer settled each ambiguity. When a later stage reviews the plan and the release, an ambiguity resolved without a recorded owner answer, an unanswered question, or an owner decision the owner never stated is reported instead of being passed over.

## Roadmap

—

## Goals

- Every ambiguity in the owner's request is settled by a recorded owner answer or is reported as unresolved by the planning gate and by the release audit; no planner assumption closes an ambiguity silently.
- A planner question is recorded, pauses the plan, and planning continues from the recorded owner answer instead of failing.
- All recorded questions and answers reach the planning gate and the release audit, and plan notes cite the owner's recorded answer for every resolved ambiguity.

## Non-Goals

- Splitting an oversized audit diff among reviewer subagents and re-verifying their findings against the full diff
- Removing tail truncation from QA, test and respec failure contexts
- Changing which agent roles are allowed to ask the owner a question, or how questions are rendered in the interactive client
- Changing how the client renders questions, project modes or screen regions
- Changing the rules of the release audit or the shape of its reported result
- Changing the planner's decomposition rules, task sizing or ordering policy
- Changing Forgel Code, the interactive client
- Adding new kinds of owner questions beyond option choices with free text and the multi-select variant

## User Decisions

| ID | Decision | Source |
|----|----------|--------|
| — | D-079: The planning gate and the release audit must verify that every ambiguity in the owner's request was resolved by a question to the owner and the recorded owner answer, not by a planner assumption; all recorded questions and answers must be in their context; a planner question must pause the plan and continue it from the recorded answer instead of ending in an error; plan notes must cite the recorded owner answer for each ambiguity; the current code must be checked before the change. | Owner's recorded request, item 5c; recorded in docs/program/decisions.md |
| — | D-081: The four items under item 5 are deferred follow-ups after the release and are now handed to work as recorded; this task is the ambiguity-resolution item of them. | Owner's recorded request, item 5; recorded in docs/program/decisions.md |
| — | D-044: A universal agent question mechanism: options plus a free-text answer, several questions as a list, with access granted only to the agents that need it. | Owner message item 3, recorded in docs/program/decisions.md |
| — | D-046: A separate multi-select question variant with a checkbox interface and a free-text form is part of the question mechanism. | Owner message item 3, recorded in docs/program/decisions.md |

## Functional Requirements

- **FR-1**: When the planner finds more than one plausible reading of the owner's request that the request itself, the recorded product decisions and the repository contents do not settle, it puts one question to the owner offering ready-made options and always allowing the owner's own text, and it produces no plan while that question is unanswered.
- **FR-2**: A question the planner puts is recorded in the project's question-and-answer history as asked by the planner, waits there for the owner's answer, and the planning attempt that asked it ends paused rather than in error or discarded.
- **FR-3**: When the owner answers a recorded planner question, planning of the same request resumes without a new owner instruction, receives the owner's recorded answer, and produces the plan without asking that same question again.
- **FR-4**: While a recorded planner question is unanswered or declined, planning produces no plan and does not continue from an assumption.
- **FR-5**: The context of the planning gate that judges a plan contains every question recorded for the project together with the answer the owner gave or the fact that it is unanswered, including questions recorded before this plan and questions asked by roles other than the planner.
- **FR-6**: The context of the release audit that judges a release contains every question recorded for the project together with the answer the owner gave or the fact that it is unanswered, including questions recorded after the release was planned or while its work ran.
- **FR-7**: For every ambiguity in the owner's request that a plan resolves, the plan's notes identify the owner's recorded answer that settled it in a way that ties the resolution to the owner's own words, and do not present that resolution as the planner's own assumption.
- **FR-8**: The planning gate verifies every ambiguity it finds in the owner's request against the recorded questions and the owner's recorded answers: it rejects a plan that resolves an ambiguity without a recorded question and a recorded owner answer, naming the unresolved ambiguity, and it accepts on this point a plan every ambiguity of which is backed by a recorded owner answer.
- **FR-9**: The release audit verifies the owner's request the release responds to against the recorded questions and answers and against the owner's actual conversation: a resolution of an ambiguity not backed by a recorded owner answer, and an owner decision or requirement attributed to the owner that the conversation does not contain, are each reported as blocking findings that prevent the release from passing its audit.
- **FR-10**: When the recorded questions show an ambiguity of the owner's request still unanswered at the planning gate or at the release audit, the ambiguity is reported as unresolved instead of being ignored, and the verification covers all ambiguities found, not only the first.

## User Stories

- As the owner, I want the planner to ask me when the request has more than one plausible reading, so that the plan reflects my decision instead of the planner's guess.
- As the owner, I want my answer to resume planning without repeating the request, so the plan continues where it paused.
- As the owner, I want plan notes to tell me which recorded answer settled each ambiguity, so I can trace every resolution to my own words.
- As the owner, I want the planning gate to reject a plan that resolved an ambiguity by assumption, so such a plan never reaches work.
- As the owner, I want the release audit to check ambiguity resolutions and decisions attributed to me against my real conversation, so a release cannot pass on an invented decision.
- As the owner, I want unanswered questions visible to the planning gate and the release audit, so an unresolved ambiguity is reported rather than ignored.

## Acceptance Criteria

- **AC-1**: Given an owner request with two plausible readings that the request, the recorded product decisions and the repository contents do not settle, planning asks the owner a question offering ready-made options and free text, records that question as asked by the planner, produces no plan, and ends paused rather than failed.
- **AC-2**: After the owner answers that recorded question, planning of the same request resumes without a new owner instruction and produces a plan that reflects the owner's answer, without asking the same question again.
- **AC-3**: A recorded planner question that is still unanswered or was declined leaves planning without a plan and without any plan built on an assumption.
- **AC-4**: The context supplied to the planning gate contains every recorded question of the project with its recorded owner answer or its unanswered state, including questions from earlier requests and questions asked by roles other than the planner.
- **AC-5**: The context supplied to the release audit contains every recorded question of the project with its recorded owner answer or its unanswered state, including questions recorded after planning of the release began.
- **AC-6**: For a plan whose notes resolve an ambiguity, the notes identify the owner's recorded answer that settled it, and no resolved ambiguity is presented as the planner's own assumption.
- **AC-7**: A plan that resolves an ambiguity of the owner's request without a recorded question and a recorded owner answer is rejected by the planning gate, and the rejection names the unresolved ambiguity.
- **AC-8**: A plan every ambiguity of which is backed by recorded owner answers passes the planning gate on that verification.
- **AC-9**: The release audit reports a blocking finding when a resolution of an ambiguity is not backed by a recorded owner answer, and when an owner decision is attributed to the owner but absent from the owner's conversation.
- **AC-10**: When the recorded questions show an ambiguity still unanswered at the planning gate or at the release audit, the verification reports it as unresolved, and every ambiguity found is reported, not only the first.

## Work Packages

### 1. The planner asks the owner and pauses instead of failing
- When the planner finds more than one plausible reading of the owner's request that the request itself, the recorded product decisions and the repository contents do not settle, it puts one question to the owner offering ready-made options and always allowing the owner's own text, and it produces no plan while that question is unanswered.
- A question the planner puts is recorded in the project's question-and-answer history as asked by the planner, waits there for the owner's answer, and the planning attempt that asked it ends paused rather than in error or discarded.
- While a recorded planner question is unanswered or declined, planning produces no plan and does not continue from an assumption.
- Given an owner request with two plausible readings that the request, the recorded product decisions and the repository contents do not settle, planning asks the owner a question offering ready-made options and free text, records that question as asked by the planner, produces no plan, and ends paused rather than failed.
- A recorded planner question that is still unanswered or was declined leaves planning without a plan and without any plan built on an assumption.

### 2. Planning resumes from the owner's recorded answer
- When the owner answers a recorded planner question, planning of the same request resumes without a new owner instruction, receives the owner's recorded answer, and produces the plan without asking that same question again.
- After the owner answers that recorded question, planning of the same request resumes without a new owner instruction and produces a plan that reflects the owner's answer, without asking the same question again.

### 3. Recorded questions and answers reach the planning gate and the release audit
- The context of the planning gate that judges a plan contains every question recorded for the project together with the answer the owner gave or the fact that it is unanswered, including questions recorded before this plan and questions asked by roles other than the planner.
- The context of the release audit that judges a release contains every question recorded for the project together with the answer the owner gave or the fact that it is unanswered, including questions recorded after the release was planned or while its work ran.
- The context supplied to the planning gate contains every recorded question of the project with its recorded owner answer or its unanswered state, including questions from earlier requests and questions asked by roles other than the planner.
- The context supplied to the release audit contains every recorded question of the project with its recorded owner answer or its unanswered state, including questions recorded after planning of the release began.

### 4. Plan notes trace each resolved ambiguity to the owner's answer
- For every ambiguity in the owner's request that a plan resolves, the plan's notes identify the owner's recorded answer that settled it in a way that ties the resolution to the owner's own words, and do not present that resolution as the planner's own assumption.
- For a plan whose notes resolve an ambiguity, the notes identify the owner's recorded answer that settled it, and no resolved ambiguity is presented as the planner's own assumption.

### 5. The planning gate rejects ambiguities closed by assumption
- The planning gate verifies every ambiguity it finds in the owner's request against the recorded questions and the owner's recorded answers: it rejects a plan that resolves an ambiguity without a recorded question and a recorded owner answer, naming the unresolved ambiguity, and it accepts on this point a plan every ambiguity of which is backed by a recorded owner answer.
- A plan that resolves an ambiguity of the owner's request without a recorded question and a recorded owner answer is rejected by the planning gate, and the rejection names the unresolved ambiguity.
- A plan every ambiguity of which is backed by recorded owner answers passes the planning gate on that verification.

### 6. The release audit verifies ambiguities against the owner's conversation
- The release audit verifies the owner's request the release responds to against the recorded questions and answers and against the owner's actual conversation: a resolution of an ambiguity not backed by a recorded owner answer, and an owner decision or requirement attributed to the owner that the conversation does not contain, are each reported as blocking findings that prevent the release from passing its audit.
- The release audit reports a blocking finding when a resolution of an ambiguity is not backed by a recorded owner answer, and when an owner decision is attributed to the owner but absent from the owner's conversation.

### 7. Unanswered ambiguities are reported as unresolved
- When the recorded questions show an ambiguity of the owner's request still unanswered at the planning gate or at the release audit, the ambiguity is reported as unresolved instead of being ignored, and the verification covers all ambiguities found, not only the first.
- When the recorded questions show an ambiguity still unanswered at the planning gate or at the release audit, the verification reports it as unresolved, and every ambiguity found is reported, not only the first.

## End-to-end Scope

—

## Scope Boundaries

- A planner question on an ambiguous owner request is recorded as an owner question and pauses the plan instead of ending in an error
- Planning resumes and produces the plan from the recorded owner answer without asking the same question again
- All recorded questions and recorded owner answers of the project are present in the context of the planning gate and of the release audit
- Plan notes cite the recorded owner answer that settled each resolved ambiguity
- The planning gate verifies every ambiguity against recorded owner answers and rejects resolutions made by assumption
- The release audit verifies ambiguity resolutions and decisions attributed to the owner against recorded answers and the owner's real conversation, reporting blocking findings
- Splitting an oversized audit diff among reviewer subagents and re-verifying their findings against the full diff
- Removing tail truncation from QA, test and respec failure contexts
- Changing which agent roles are allowed to ask the owner a question, or how questions are rendered in the interactive client
- Changing how the client renders questions, project modes or screen regions
- Changing the rules of the release audit or the shape of its reported result
- Changing the planner's decomposition rules, task sizing or ordering policy
- Changing Forgel Code, the interactive client
- Adding new kinds of owner questions beyond option choices with free text and the multi-select variant

## Risks

- The paused state of a pending planning question must survive restarts and the next run for the same request; otherwise the owner's recorded answer cannot resume that request and the owner would be asked again.
- Gathering all recorded questions and answers into the planning gate and release audit contexts makes those contexts grow with project history and could crowd the room the model has available; windowing an oversized audit input is a separate change, so this change must still deliver the complete record.
- Broadening the release audit to the owner's real conversation can surface mismatches from earlier releases; the verification must report them without turning unrelated earlier history into a blocking finding for the audited release.
- The planner currently turns a question into a failure; changing that shared planning path can regress unambiguous requests if the no-question path is not kept intact.
- Owner answers can be free text that matches no ready-made option; every recorded answer must keep the owner's own words rather than only a selected label.

## Open Questions

- None.

## Assumptions

- A declined planner question keeps planning paused and produces no plan until the owner changes the answer.
- When a recorded answer still leaves a distinct reading unresolved, the planner asks a further recorded question rather than assuming.
- The owner request an ambiguity is verified against is the request the plan or the release responds to; recorded questions from other requests still appear in the context.
- A recorded answer is cited in plan notes by enough of the question and the owner's own words to make the resolution traceable; the exact wording is a wording choice, not fixed here.
- The release audit already re-checks owner decisions recorded during the release against the real conversation; this task extends that same verification to ambiguity resolutions.
- Recorded questions and answers reach the planning gate and the release audit as context supplied to those model-driven roles, not as wording added to their role descriptions.

## Related Documents

- docs/program/decisions.md
- docs/program/state.md
- docs/prompts.md

## Revision History

- 1.0.0 — initial specification for the task requiring recorded owner answers for request ambiguities in planning, the planning gate and the release audit
- 1.1.0 — grouped requirements and acceptance into cohesive work packages and removed implementation detail from constraints, assumptions and risks
- 1.2.0 — gave every work package a title and kept requirements and acceptance consistent with the grouping
