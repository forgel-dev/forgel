# Task Spec: Report pending agent questions in the engine session state

## Document Information

| Field | Value |
|-------|-------|
| Feature | Report pending agent questions in the engine session state |
| Project | — |
| Task | `20261211134716_report-pending-agent-questions-in-the-en` |
| Plan | `20261210101435_make-the-forgel-code-terminal-client-red` |
| Repository | `main` |
| Status | Specification |
| Version | 1.0.0 |
| Created | 2026-12-11T13:47:16+00:00 |
| Source | Plan `20261210101435_make-the-forgel-code-terminal-client-red` |
| Author | Forgel requirements writer |

## Research

—

## Overview

The engine records the questions a project's agents are waiting on, but the state a client reads for a session does not carry them. A client therefore cannot show the owner who is asking what, which choices exist, or that a decision is outstanding, and a session that is doing nothing gives no sign that agents are blocked on the owner. The user-facing documentation describing the session state also does not say what it reports about waiting questions, so the text and the engine cannot be checked against each other.

**Outcome:** The state reported for a session carries every question waiting for the owner's decision in that session's project, each with its identifier, the asking agent, the question text and its answer form, together with the offered choices where the form offers them. Waiting questions stay reported on every look for as long as no answer is recorded, including while the session sits idle, and a question stops being reported once the owner's answer is recorded. With no project selected the reported state carries no questions. The user-facing documentation describing the session state states exactly this behaviour and matches what the engine really reports.

## Product Intent

A client reading the session state can show the owner the questions a project's agents are waiting on and carry the owner's answer back, so agent decisions reach the owner through the same surface the client already reads.

## User Experience

The owner opens the client on a project in which an agent needs a decision and sees the waiting questions with who is asking, what is asked, and the choices or the free-text form available. The owner answers, and on the next look that question is gone while the others remain. With no project selected no questions appear, and a session that is doing nothing still shows what is outstanding.

## Roadmap

—

## Goals

- A client reading the session state has enough to show who asks what, with which choices, without asking the engine anything else.
- Outstanding agent decisions stay visible to the owner even when the session does nothing.
- An answered question leaves the reported set, so a client never presents a settled decision as outstanding.
- No selected project means no questions, so one project's decisions are never attributed to another.
- The documentation covering the session state and the engine's real reporting say the same thing.

## Non-Goals

- Building, restyling or changing the interactive client's rendering, keyboard handling, question layout or answer entry.
- Designing or changing how an agent poses a question, how access to the question mechanism is granted, or how the owner's answer is recorded, beyond reading them.
- Presenting deployment, staging or compliance approvals as agent questions.
- Pushing, notifying or streaming questions by any route other than the reported session state.
- Changing the other content the session state already reports.
- Any automated check of any kind that reads documentation text; documentation correctness is judged by review.
- Any publishing or release step.

## User Decisions

| ID | Decision | Source |
|----|----------|--------|
| — | A universal agent question mechanism exists: predefined options plus a free-text answer, several questions presented as a list, and access granted only to agents that need it. | docs/program/decisions.md, D-044 (owner message, item 3) |
| — | The client renders questions as options with a choose-or-type-your-own answer, like Claude Code. | docs/program/decisions.md, D-045 (owner message, item 3) |
| — | A separate multi-select variant with a checkbox interface and a free-text form is required. | docs/program/decisions.md, D-046 (owner message, item 3) |
| — | The client is a thin UI over the engine; model access, the sandbox, checks, review and approval stay in the engine. | docs/program/decisions.md, D-002 (owner, 2026-11-16 18:31) |
| — | Every client-facing operation returns a single answer in one stable form, and the active project is held as an engine-side session with a default key. | docs/program/decisions.md, D-007 (owner accepted the proposal, 2026-11-16 18:34) |
| — | Tests that read documentation text are forbidden, because such tests were written before those rules and make the process loop; correctness of documentation is judged by reading it. | docs/program/decisions.md, D-023 (owner message about the documentation test) |

## Functional Requirements

- **FR-1**: Every question of the session's project that is waiting for the owner's decision appears in the state reported for that session, each with an identifier unique within the project and stable for as long as the question waits, the agent that asked it, the question text and its answer form.
- **FR-2**: The reported answer form tells three cases apart: free text only; exactly one of the offered options or a free-text answer; and any number of the offered options together with a free-text answer.
- **FR-3**: When the answer form offers options, the reported question carries them, each with its label and, where the asking agent supplied one, its description, in the order the asking agent offered them.
- **FR-4**: A waiting question stays reported on every later look for as long as no answer is recorded for it, including looks taken while the session sits idle and makes no progress.
- **FR-5**: Once the owner's answer for a question is recorded, that question is no longer reported, while other waiting questions of the same project continue to be reported.
- **FR-6**: A question waiting in another project is never reported in the state of this session's project, whatever its identifier, its text or its asking agent.
- **FR-7**: When no project is selected for the session, the reported state carries no questions at all, even while questions wait in projects.
- **FR-8**: The user-facing documentation that covers the session state says that the state reports the session project's waiting questions with their identifier, asking agent, question text, answer form and offered options; that they are reported while they wait, including while the session is idle; that a question stops being reported once the owner's answer is recorded; and that no selected project means no questions; and the text agrees with what the engine really reports.

## User Stories

- As the owner, I want the state reported for my project's session to list the questions its agents are waiting on so that a client can show them without any other channel.
- As the owner, I want each waiting question to tell me who is asking and which choices exist so that I can decide without asking back.
- As the owner, I want a question to disappear once I have answered it so that I never wonder whether my decision arrived.
- As the owner, I want outstanding questions to stay visible while the session does nothing so that a quiet session does not look like progress.
- As the owner, I want no questions reported when I have selected no project so that one project's decisions are never shown as another's.
- As a reader of the project's documentation, I want the description of what the session state reports about questions to match reality.

## Acceptance Criteria

- **AC-1**: With one question waiting in the session's project, a look at the reported state shows that question with an identifier, the asking agent, the question text and its answer form, and the identifier is unchanged on a later look while the question still waits. Judged by the repository checks.
- **AC-2**: A free-text-only question, a question offering one option or free text, and a question offering several options are reported distinguishably, and a question accepting several answers is never reported as accepting one. Judged by the repository checks.
- **AC-3**: A question offering options reports each of them with its label in the offered order, shows a description only where one was supplied, and a free-text-only question reports no options. Judged by the repository checks.
- **AC-4**: Repeated looks at the reported state, including looks taken while the session sits idle and progresses nothing, keep reporting the same waiting question until an answer is recorded. Judged by the repository checks.
- **AC-5**: After the owner's answer for one of two waiting questions is recorded, the next look reports the second question and no longer reports the answered one. Judged by the repository checks.
- **AC-6**: While questions wait in two different projects, a look at the session of one of them reports only that project's questions. Judged by the repository checks.
- **AC-7**: With no project selected, the reported state carries no questions while questions wait in projects. Judged by the repository checks.
- **AC-8**: The documentation covering the session state sets out the reported questions, their answer forms and offered options, that they persist while waiting, that they disappear once answered, and that no selected project means none; a reader comparing the text with a real look at the reported state finds them consistent. Judged by review.

## Work Packages

### 1. A waiting question and its content become visible to a client
- Every question of the session's project that is waiting for the owner's decision appears in the state reported for that session, each with an identifier unique within the project and stable for as long as the question waits, the agent that asked it, the question text and its answer form.
- The reported answer form tells three cases apart: free text only; exactly one of the offered options or a free-text answer; and any number of the offered options together with a free-text answer.
- When the answer form offers options, the reported question carries them, each with its label and, where the asking agent supplied one, its description, in the order the asking agent offered them.
- With one question waiting in the session's project, a look at the reported state shows that question with an identifier, the asking agent, the question text and its answer form, and the identifier is unchanged on a later look while the question still waits. Judged by the repository checks.
- A free-text-only question, a question offering one option or free text, and a question offering several options are reported distinguishably, and a question accepting several answers is never reported as accepting one. Judged by the repository checks.
- A question offering options reports each of them with its label in the offered order, shows a description only where one was supplied, and a free-text-only question reports no options. Judged by the repository checks.

### 2. Questions persist while waiting and disappear once answered
- A waiting question stays reported on every later look for as long as no answer is recorded for it, including looks taken while the session sits idle and makes no progress.
- Once the owner's answer for a question is recorded, that question is no longer reported, while other waiting questions of the same project continue to be reported.
- Repeated looks at the reported state, including looks taken while the session sits idle and progresses nothing, keep reporting the same waiting question until an answer is recorded. Judged by the repository checks.
- After the owner's answer for one of two waiting questions is recorded, the next look reports the second question and no longer reports the answered one. Judged by the repository checks.

### 3. Questions belong to one project or to none
- A question waiting in another project is never reported in the state of this session's project, whatever its identifier, its text or its asking agent.
- When no project is selected for the session, the reported state carries no questions at all, even while questions wait in projects.
- While questions wait in two different projects, a look at the session of one of them reports only that project's questions. Judged by the repository checks.
- With no project selected, the reported state carries no questions while questions wait in projects. Judged by the repository checks.

### 4. Documentation states what the engine really reports
- The user-facing documentation that covers the session state says that the state reports the session project's waiting questions with their identifier, asking agent, question text, answer form and offered options; that they are reported while they wait, including while the session is idle; that a question stops being reported once the owner's answer is recorded; and that no selected project means no questions; and the text agrees with what the engine really reports.
- The documentation covering the session state sets out the reported questions, their answer forms and offered options, that they persist while waiting, that they disappear once answered, and that no selected project means none; a reader comparing the text with a real look at the reported state finds them consistent. Judged by review.

## End-to-end Scope

—

## Scope Boundaries

- Reporting the waiting questions of the session's project in the state a session reports.
- Each reported question carrying a stable identifier, the asking agent, the question text and the answer form.
- Reporting the offered choices with their labels, and their descriptions where the asking agent supplied them.
- Distinguishing free-text-only, one-option-or-free-text, and several-options answer forms.
- Keeping waiting questions reported on every look while no answer is recorded, including while the session is idle.
- Dropping a question once the owner's answer for it is recorded.
- Reporting no questions when no project is selected.
- Describing this behaviour in the user-facing documentation that covers the session state, consistent with what the engine reports.
- Building, restyling or changing the interactive client's rendering, keyboard handling, question layout or answer entry.
- Designing or changing how an agent poses a question, how access to the question mechanism is granted, or how the owner's answer is recorded, beyond reading them.
- Presenting deployment, staging or compliance approvals as agent questions.
- Pushing, notifying or streaming questions by any route other than the reported session state.
- Changing the other content the session state already reports.
- Any automated check of any kind that reads documentation text; documentation correctness is judged by review.
- Any publishing or release step.

## Risks

- If the engine does not yet keep a record of agent questions and the owner's answers, the reported behaviour cannot be exercised at all, and producing a look-alike record instead would not prove it.
- A question posed before the session's project changed may be attributed to the wrong project, so it either vanishes or leaks into another project's reported state.
- Deployment, staging or compliance approvals could be mistaken for agent questions and reported as such, mixing a product decision with a release approval.
- The owner-visible result in the terminal depends on the client's own work; this task alone does not put a question on the client's screen.
- Documentation written before the reported content settles can drift from the engine, and only reading can catch that.
- A look taken while an answer is being recorded could report a question that is about to disappear, or hide one that is still waiting; the reported set has to settle on the look taken after the answer is recorded.
- The client's own behaviours for picking an option, typing an answer, choosing several answers and showing a list of questions are proven on the client side; a regression here would surface there, not in this task's own proof.

## Open Questions

- None.

## Assumptions

- The engine already keeps a record of the questions its agents pose and of the owner's answers; this task reports that record rather than creating it.
- A question that offers one choice also accepts the owner's own typed answer, so its reported form is 'one option or free text', not 'one option only'.
- A question that accepts several choices also accepts the owner's own typed answer alongside the selected options.
- A free-text-only question offers no options at all.
- The order in which waiting questions are listed is not prescribed; only their presence and content are.
- The session already knows whether a project is selected; this task adds the questions, not the project selection.
- An answer counts as recorded when the engine records it, whichever surface the owner used to give it.
- Question text is reported as the asking agent wrote it, without translation or rewriting.
- The full-stack proof of the product's user experience is produced once for the whole change set; this task's own proof is the repository checks plus a reading of the documentation text.

## Related Documents

- docs/program/decisions.md
- docs/program/state.md

## Revision History

- 1.0.0 — Initial specification: waiting agent questions reported in the session state, with answer forms, persistence while waiting, removal after the recorded answer, no questions without a project, and documentation kept consistent by review.
- 1.1.0 — Grouped requirements and acceptance into four cohesive work packages with integer indices; removed commands, file paths and other implementation detail from requirements, acceptance, constraints, goals, risks, assumptions and user stories, leaving observable behaviour only; documentation criteria remain review-only with no automated check that reads documentation text; no test command declared for this task.
- 1.2.0 — Gave every work package an explicit title; restated recorded decisions without interface wording; removed the remaining process and runtime references from assumptions and risks; declared no end-to-end run for this task.
