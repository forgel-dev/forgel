# Task Spec: Report pending agent questions to an idle session and hand the owner's recorded answer to the asking agent

## Document Information

| Field | Value |
|-------|-------|
| Feature | Report pending agent questions to an idle session and hand the owner's recorded answer to the asking agent |
| Project | — |
| Task | `20261211103307_report-pending-agent-questions-to-an-idl` |
| Plan | `20261210101435_make-the-forgel-code-terminal-client-red` |
| Repository | `main` |
| Status | Specification |
| Version | 1.0.0 |
| Created | 2026-12-11T10:33:07+00:00 |
| Source | Plan `20261210101435_make-the-forgel-code-terminal-client-red` |
| Author | Forgel requirements writer |

## Research

—

## Overview

An owner sitting at an interactive client prompt learns nothing about the questions agents are waiting on: the engine's reported session state names the running work but not the decision a product or planning agent has put to the owner, so the owner must send a message before a waiting question becomes visible. There is also no guarantee that the owner's decision lands on the question it was given for, or that the asking agent receives it once, after every question posed in the same delivery is settled, and nothing keeps approval and staging gates from being confused with those agent questions.

**Outcome:** The engine's reported session state names every question an agent waits on, with the question's text, each predefined option's label and description, whether it takes one answer or several, and the project it belongs to, so a session that sends nothing still sees a waiting question appear. Answering records exactly that decision against that question — one option, the owner's typed words, several options, or several options with typed words — the question stops waiting and is handed once to the agent that asked, which continues with exactly that decision only after every question of the delivery is settled. No answer reaches another question, an unanswered question keeps waiting, and approval and staging gates never surface as agent questions.

## Product Intent

Make Forgel Code a Claude Code-level interactive client by giving the owner a first-class structured question surface: a granted agent asks the owner for a decision with options plus a free-text answer, several questions are answered as a list, a question can take several answers, and the owner's decision returns to the agent that asked it. The engine carries the questions and the answers; the client only shows them and forwards the owner's choice.

## User Experience

While the owner sits at the prompt and types nothing, a question an agent is waiting on appears with its text, its options with their labels and descriptions, whether it takes one answer or several, and the project it belongs to. The owner picks an option, types words of their own, checks several options, or checks options and adds words; that decision is recorded against that same question, the question disappears from the waiting list, and the agent that asked carries on with exactly that answer. Questions the owner has not answered stay waiting, and the engine's approval and staging gates never look like agent questions.

## Roadmap

—

## Goals

- A waiting question is visible in the reported session state without the owner sending anything.
- Every reported question carries its text, its options with labels and descriptions, its single-or-several nature and its project.
- Answering records exactly the owner's decision against the question it was given for.
- The asking agent receives that decision once, after its whole delivery is settled, and continues with it.
- No answer crosses to another question and no unanswered question loses its waiting state.
- Approval and staging gates stay separate from agent questions.

## Non-Goals

- Drawing questions in the client's terminal interface, their keyboard handling, checkboxes and layout
- Command entry and the client's other input behaviour
- Changing how approval gates, staging gates, release audit or release publication work
- Adding question kinds beyond one-of-many, several-of-many and the owner's own typed words
- Letting the client reach the model, read project files or run checks itself
- Redesigning the engine's command surface

## User Decisions

| ID | Decision | Source |
|----|----------|--------|
| — | A universal agent question mechanism: options plus a free-text answer, several questions as a list, access granted only to agents that need it. | D-044, owner message item 3 |
| — | Forgel Code renders questions as options with choose-or-type-your-own. | D-045, owner message item 3 |
| — | A separate multi-select variant with a checkbox UI and a free-text form is required. | D-046, owner message item 3 |
| — | Real-terminal end-to-end verification remains mandatory and must fail on a regression. | D-051, from D-019, D-020, D-041 and the new message |
| — | Verification on stubs or simulated input does not count; the real client's terminal handling must be exercised. | D-019, D-020, owner message 2026-12-02 |
| — | The client is a thin UI over the engine's parameterized commands; model access, the sandbox, independent QA, review and release approval stay in the engine. | D-002, D-012 |
| — | Changing the engine itself is permitted when it is required to reach the agreed experience. | D-017, D-022, D-026 |

## Functional Requirements

- **FR-1**: While a client session follows the engine and the owner sends nothing, the reported session state names every question an agent is waiting on for that session's scope, in the order the questions were asked.
- **FR-2**: Each reported question states the question's text, the project it belongs to, and whether it takes a single answer or several.
- **FR-3**: Each reported question states every predefined option with its label and its description, in the order the agent offered them.
- **FR-4**: Every question offers the owner's own typed answer in addition to its predefined options.
- **FR-5**: A question raised while a session is open appears in that session's reported state without the owner sending anything of their own, and remains reported for as long as it waits.
- **FR-6**: A session following one project reports that project's waiting questions only; a session following everything reports each waiting question with the project it belongs to and never attributes a question to another project.
- **FR-7**: Answering a question that takes a single answer with one predefined option records exactly that option, with the label and description the agent offered, against that question.
- **FR-8**: Answering a question with the owner's own typed words records exactly those words against that question, unchanged.
- **FR-9**: Answering a question that takes several answers with a chosen set of options records exactly that set against that question, in the order the options were offered.
- **FR-10**: Answering a question that takes several answers with a chosen set of options together with the owner's typed words records both against that question.
- **FR-11**: An answer is recorded only against the question it was given for and is never applied to another question.
- **FR-12**: An answer that does not fit its question is not recorded and leaves the question waiting: a single-answer question records exactly one decision, either one predefined option or the owner's typed words and never both, and a several-answer submission with nothing chosen and no typed words records nothing.
- **FR-13**: A question with no recorded answer keeps waiting and stays in the reported session state; a question that received an answer no longer waits and no longer appears as pending.
- **FR-14**: A recorded answer is handed to the agent that asked the question, naming the question it answers and the decision taken, with the option labels, their descriptions and the owner's typed words as recorded.
- **FR-15**: The answer of a question is handed over once and only after every question pending with it in the same delivery is settled; a question still waiting holds the delivery of that whole set.
- **FR-16**: A handed-over answer is never handed to the asking agent again: a further read of the session state, and a session reopened after the answer was recorded, do not deliver it a second time.
- **FR-17**: A question raised before the owner next follows the session, and the answer recorded for it, survive both events: the waiting question is reported and the recorded decision is delivered once.
- **FR-18**: Only an agent granted the ability to ask the owner can raise such a question or receive an answer through this mechanism; an agent without the grant neither raises a question nor receives an answer.
- **FR-19**: Reporting a question and recording an answer never present an approval gate or a staging gate of the engine as a question, never record an answer given for a question as a decision on such a gate, and never report a decision on such a gate as the answer to a question.

## User Stories

- As the owner, I want a question an agent is waiting on to appear while I sit at the prompt and type nothing, so that I do not have to send a message to discover it.
- As the owner, I want to see each option's label and description and to know whether the question takes one answer or several, so that I can decide without guessing.
- As the owner, I want to answer with an option, with my own words, with several options, or with several options and my words, so that the decision I meant is the decision recorded.
- As the owner, I want an approval or staging gate to stay out of my agent questions, so that I never confuse the two decisions.
- As an agent that asked a question, I want the owner's decision handed to me once after the whole set is settled, so that I can continue with exactly that decision and never act twice on it.

## Acceptance Criteria

- **AC-1**: With a granted agent waiting on one question and the owner having sent nothing, the session state reported for a session following that project names the question with its text and the project it belongs to.
- **AC-2**: That same reported state presents each predefined option with its label and its description in the order offered, and states whether the question takes a single answer or several.
- **AC-3**: A question raised while a session is already open becomes part of that session's reported state without the owner sending anything of their own, and stays there for as long as it waits.
- **AC-4**: Every reported question offers the owner's own typed answer alongside its predefined options.
- **AC-5**: A session following exactly one project reports that project's waiting questions and none of another project's.
- **AC-6**: A session following every project reports each waiting question together with the project it belongs to, and no question is attributed to a project it was not asked in.
- **AC-7**: Picking one predefined option on a question that takes a single answer records exactly that option, with its label and description, against that question.
- **AC-8**: Answering a question with the owner's own typed words records exactly those words against that question, unchanged.
- **AC-9**: Answering a question that takes several answers records exactly the chosen options in the order they were offered, and when the owner adds typed words the recorded decision carries those words as well.
- **AC-10**: An answer that does not fit its question — a predefined option together with typed words on a single-answer question, or neither an option nor typed words on a several-answer question — records nothing and leaves that question waiting.
- **AC-11**: An answer given for one question is recorded against that question alone and never appears as the decision of another waiting question.
- **AC-12**: A question with no recorded answer keeps waiting and stays in the reported session state, while a question that received one no longer waits and no longer appears as pending.
- **AC-13**: The agent that asked a question receives, with that question named, the decision recorded for it: the chosen option labels with their descriptions and the owner's typed words as recorded.
- **AC-14**: An answer reaches the asking agent once every question pending with it in the same delivery is settled; while any of them waits, none of them is handed over.
- **AC-15**: An answer handed to the asking agent is never handed over again: neither a further read of the session state nor reopening the session after the answer was recorded delivers it a second time.
- **AC-16**: A question raised before the owner next follows the session and the answer recorded for it are durable: the next time the owner follows that project the waiting question is reported and the recorded decision is delivered once.
- **AC-17**: An agent that has not been granted the ability to ask the owner neither raises such a question nor receives an answer through this mechanism.
- **AC-18**: An approval gate or a staging gate of the engine never appears as an agent question and never receives an answer given for a question, and a decision on such a gate never appears as the decision of a question.

## Work Packages

### 1. A waiting question appears without the owner sending anything
- While a client session follows the engine and the owner sends nothing, the reported session state names every question an agent is waiting on for that session's scope, in the order the questions were asked.
- A question raised while a session is open appears in that session's reported state without the owner sending anything of their own, and remains reported for as long as it waits.
- With a granted agent waiting on one question and the owner having sent nothing, the session state reported for a session following that project names the question with its text and the project it belongs to.
- A question raised while a session is already open becomes part of that session's reported state without the owner sending anything of their own, and stays there for as long as it waits.

### 2. What a reported question carries
- Each reported question states the question's text, the project it belongs to, and whether it takes a single answer or several.
- Each reported question states every predefined option with its label and its description, in the order the agent offered them.
- Every question offers the owner's own typed answer in addition to its predefined options.
- That same reported state presents each predefined option with its label and its description in the order offered, and states whether the question takes a single answer or several.
- Every reported question offers the owner's own typed answer alongside its predefined options.

### 3. Which project a reported question belongs to
- A session following one project reports that project's waiting questions only; a session following everything reports each waiting question with the project it belongs to and never attributes a question to another project.
- A session following exactly one project reports that project's waiting questions and none of another project's.
- A session following every project reports each waiting question together with the project it belongs to, and no question is attributed to a project it was not asked in.

### 4. Recording the owner's decision in each of its forms
- Answering a question that takes a single answer with one predefined option records exactly that option, with the label and description the agent offered, against that question.
- Answering a question with the owner's own typed words records exactly those words against that question, unchanged.
- Answering a question that takes several answers with a chosen set of options records exactly that set against that question, in the order the options were offered.
- Answering a question that takes several answers with a chosen set of options together with the owner's typed words records both against that question.
- Picking one predefined option on a question that takes a single answer records exactly that option, with its label and description, against that question.
- Answering a question with the owner's own typed words records exactly those words against that question, unchanged.
- Answering a question that takes several answers records exactly the chosen options in the order they were offered, and when the owner adds typed words the recorded decision carries those words as well.

### 5. An answer stays with its own question and an unanswered question keeps waiting
- An answer is recorded only against the question it was given for and is never applied to another question.
- An answer that does not fit its question is not recorded and leaves the question waiting: a single-answer question records exactly one decision, either one predefined option or the owner's typed words and never both, and a several-answer submission with nothing chosen and no typed words records nothing.
- A question with no recorded answer keeps waiting and stays in the reported session state; a question that received an answer no longer waits and no longer appears as pending.
- An answer that does not fit its question — a predefined option together with typed words on a single-answer question, or neither an option nor typed words on a several-answer question — records nothing and leaves that question waiting.
- An answer given for one question is recorded against that question alone and never appears as the decision of another waiting question.
- A question with no recorded answer keeps waiting and stays in the reported session state, while a question that received one no longer waits and no longer appears as pending.

### 6. Handing the decision to the asking agent once, after the whole set is settled
- A recorded answer is handed to the agent that asked the question, naming the question it answers and the decision taken, with the option labels, their descriptions and the owner's typed words as recorded.
- The answer of a question is handed over once and only after every question pending with it in the same delivery is settled; a question still waiting holds the delivery of that whole set.
- A handed-over answer is never handed to the asking agent again: a further read of the session state, and a session reopened after the answer was recorded, do not deliver it a second time.
- A question raised before the owner next follows the session, and the answer recorded for it, survive both events: the waiting question is reported and the recorded decision is delivered once.
- The agent that asked a question receives, with that question named, the decision recorded for it: the chosen option labels with their descriptions and the owner's typed words as recorded.
- An answer reaches the asking agent once every question pending with it in the same delivery is settled; while any of them waits, none of them is handed over.
- An answer handed to the asking agent is never handed over again: neither a further read of the session state nor reopening the session after the answer was recorded delivers it a second time.
- A question raised before the owner next follows the session and the answer recorded for it are durable: the next time the owner follows that project the waiting question is reported and the recorded decision is delivered once.

### 7. Who may ask, and staying apart from approval and staging gates
- Only an agent granted the ability to ask the owner can raise such a question or receive an answer through this mechanism; an agent without the grant neither raises a question nor receives an answer.
- Reporting a question and recording an answer never present an approval gate or a staging gate of the engine as a question, never record an answer given for a question as a decision on such a gate, and never report a decision on such a gate as the answer to a question.
- An agent that has not been granted the ability to ask the owner neither raises such a question nor receives an answer through this mechanism.
- An approval gate or a staging gate of the engine never appears as an agent question and never receives an answer given for a question, and a decision on such a gate never appears as the decision of a question.

## End-to-end Scope

—

## Scope Boundaries

- The engine's reported session state carries every waiting agent question without the owner sending anything
- Each reported question carries its text, its options with labels and descriptions, its single-or-several nature and its project
- The owner's decision is recorded against exactly the question it was given for, in the four forms the owner uses
- A recorded answer settles its question and is handed once to the asking agent after every question of the delivery is settled
- Unanswered questions keep waiting; answers never cross to another question
- Approval gates and staging gates stay separate from agent questions
- Drawing questions in the client's terminal interface, their keyboard handling, checkboxes and layout
- Command entry and the client's other input behaviour
- Changing how approval gates, staging gates, release audit or release publication work
- Adding question kinds beyond one-of-many, several-of-many and the owner's own typed words
- Letting the client reach the model, read project files or run checks itself
- Redesigning the engine's command surface

## Risks

- Delivery may be lost or repeated if the record of which answers were already handed over is not durable; reopening a session after an answer is the case that exposes it.
- Reading the delivery set too broadly would stall an agent behind an unrelated later question; reading it too narrowly would hand an answer over before its companions are settled.
- Question reporting shares the reported session state with approval and staging gates, so a gate may leak into the owner's question list and an owner's answer may be mistaken for a gate decision.
- Reporting a question only after the owner sends something would recreate the gap this task closes; a session that sits idle must still see it appear.
- A long typed answer or a question with many options may be truncated, hiding part of the decision.
- A question the owner never answers holds its whole delivery open, so the agent that asked keeps waiting; this is accepted because only the owner can make that decision.
- The owner-visible question surface belongs to the client work of the same release, so if that work is not in place the terminal question scenarios are red for a reason outside this task.

## Open Questions

- None.

## Assumptions

- A question is settled when an answer is recorded for it; a question the owner simply leaves alone is never settled by itself.
- Questions pending together in one delivery are the unanswered questions of the same asking agent at the moment the owner answers.
- The order of a delivery is the order in which the questions were asked.
- A question's project is the project it was asked in and does not change while it waits.
- The owner's typed words are recorded exactly as typed, and a several-answer decision carries both the chosen options and those words when both are given.
- A single-answer question takes exactly one decision, so a submission offering an option and typed words is refused rather than merged.
- The mechanism begins with the product and planning agents holding the grant, and other agents are granted later without changing the mechanism.

## Related Documents

- PLAN.md
- docs/program/decisions.md
- docs/program/state.md

## Revision History

- 1.0.0 — initial specification of reporting pending agent questions to an idle session and handing the owner's recorded answer to the asking agent.
- 1.1.0 — grouped requirements and acceptance into cohesive work packages of at most four acceptance criteria each.
- 1.2.0 — gave every work package its own title so none is unnamed.
