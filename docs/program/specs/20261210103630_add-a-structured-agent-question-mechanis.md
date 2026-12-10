# Task Spec: Add a structured agent question mechanism to the engine

## Document Information

| Field | Value |
|-------|-------|
| Feature | Add a structured agent question mechanism to the engine |
| Project | — |
| Task | `20261210103630_add-a-structured-agent-question-mechanis` |
| Plan | `20261210101435_make-the-forgel-code-terminal-client-red` |
| Repository | `main` |
| Status | Specification |
| Version | 1.0.0 |
| Created | 2026-12-10T10:36:30+00:00 |
| Source | Plan `20261210101435_make-the-forgel-code-terminal-client-red` |
| Author | Forgel requirements writer |

## Research

—

## Overview

The product has no way for an agent that needs a decision to put a structured question to the owner: it can only stop, guess, or wait for free-form chat text that is not tied to the decision it needs. The owner therefore has no first-class surface where a decision is stated as ready-made options plus their own words, where several pending decisions arrive as a list, or where more than one option may be chosen at once.

**Outcome:** The product offers one generic question mechanism: an agent holding the capability puts a decision question to the owner with a short prompt, an ordered set of ready-made options each carrying a label and a short description, and an always-available way for the owner to answer in their own words; a separate multi-select form accepts more than one option plus free text; several pending questions are delivered as an ordered list and each answer returns to the agent that asked, attached to its own question; an agent without the capability cannot ask; a declined or unanswered question tells the asking agent plainly that no decision was given.

## Product Intent

Give the owner a dependable decision surface inside a Claude Code class of experience — the agent asks, the owner picks or types, and the agent continues with the real decision instead of inventing one — while keeping the mechanism generic so any agent that needs it can be granted it.

## User Experience

When an agent needs a decision it poses a question with a few ready-made options and a way to answer in the owner's own words. The owner picks one option or types the answer; when more than one answer is valid the question arrives in a multi-select form and the owner ticks the options and may add their own text. If several decisions are pending they arrive together as a list and are answered one by one. The agent then continues with exactly what the owner decided, and when the owner declines, the agent is told plainly that no decision was given.

## Roadmap

—

## Goals

- Any agent that needs a decision can obtain it from the owner as a structured choice, including the owner's own words.
- More than one answer can be chosen where several answers are valid.
- Several pending decisions arrive as a list and each is answered and delivered to its own asker.
- Only agents that need the capability can ask.
- An agent continues with the owner's real decision, and a declined decision is reported instead of invented.

## Non-Goals

- Rendering questions, option lists, checkboxes or free-text forms in the terminal client; that is a separate client-side change.
- Slash-command entry, suggestion lists, paste handling, resize redraw and the client's project modes.
- Redesigning the approval gates, the staging and production human gates, reviews or release auditing.
- Building a general interview or survey framework beyond a decision question with options, free text, a multi-select variant and a list of pending questions.
- Changing which agents exist, what work they do, or how model access and the sandbox behave.

## User Decisions

| ID | Decision | Source |
|----|----------|--------|
| — | A universal agent question mechanism: options plus a free-text answer, several questions as a list, access granted only to agents that need it. | D-044, owner message, item 3 of the recorded decision log |
| — | Forgel Code renders questions as options with choose-or-type-your-own, like the reference product; the product side of that contract is what makes the rendering possible. | D-045, owner message, item 3 of the recorded decision log |
| — | A separate multi-select variant with more than one choosable answer and a free-text answer is required. | D-046, owner message, item 3 of the recorded decision log |
| — | Changing the product's own engine is permitted in this line of work when it is required to reach the agreed experience; such changes must be justified in the task report. | D-017 and D-022 of the recorded decision log |
| — | Real-terminal end-to-end verification remains mandatory and must fail on a regression; the question flow is part of what it must cover. | D-051 of the recorded decision log |

## Functional Requirements

- **FR-1**: Asking a question: a granted agent can put a decision question to the owner consisting of a short prompt, an ordered set of ready-made options each carrying a label and a short description, and an always-available way for the owner to answer in their own words.
- **FR-2**: Asking a question: a single-select question is answered by exactly one thing — one of the offered options or the owner's own text — and choosing an option discards a previously typed custom answer while typing a custom answer discards a previously chosen option.
- **FR-3**: Asking a question: the answer delivered to the asking agent identifies the chosen option by its label, or states that the answer is the owner's own text, and carries that text exactly as the owner wrote it, with nothing else attached.
- **FR-4**: Asking a question: an agent that puts a question suspends its own turn until an answer or a decline exists; it neither continues nor assumes a default decision meanwhile.
- **FR-5**: Multi-select questions: a multi-select question allows more than one of the offered options to be chosen at once and, in addition, the owner's own text.
- **FR-6**: Multi-select questions: the delivered multi-select answer carries exactly the options the owner chose, in the order they were offered, plus the owner's own text when one was given, and never an option that was not chosen.
- **FR-7**: Multi-select questions: a multi-select answer with nothing chosen and no own text is refused rather than delivered as a decision, and the owner is asked again.
- **FR-8**: Several pending questions: several pending questions are delivered together as an ordered list, the owner answers them one by one, and each answer reaches the asking agent attached to the question it answers.
- **FR-9**: Several pending questions: an answer is never applied to a question other than the one the owner answered, whether the questions come from different agents or from the same agent at different times.
- **FR-10**: Access and outcome: only an agent that holds the question capability can put a question; an agent without it cannot put one and continues its work as it does today.
- **FR-11**: Access and outcome: when a question is declined or left unanswered, the asking agent is told that no decision was given and does not proceed as though an answer existed.
- **FR-12**: Access and outcome: the mechanism is generic — access is granted per agent, and an agent granted the capability later can use it without any change to the mechanism itself.
- **FR-13**: Access and outcome: every question and its answer, including the declined case, remains visible in the conversation history together with the agent that asked, so both the owner and the agent can see what was decided.

## User Stories

- As the owner I want an agent that needs a decision to offer me a few ready-made options and let me answer in my own words, so that I decide quickly instead of writing prose.
- As the owner I want to choose several answers at once when more than one is valid, so that I need not describe combinations in words.
- As the owner I want several pending questions shown together as a list, so that I answer them in one go.
- As the owner I want a declined decision to be reported plainly, so that the agent does not proceed on an invented answer.
- As an agent I want the owner's decision returned to me attached to my question, so that I continue with the real choice.

## Acceptance Criteria

- **AC-1**: Asking a question: an agent holding the capability puts a single-select question with three ready-made options and the owner's own words available; the answer delivered to that agent names the chosen option and the agent resumes with it.
- **AC-2**: Asking a question: switching a single-select question between a chosen option and typed text leaves exactly one answer, and the delivered answer matches the owner's last choice.
- **AC-3**: Asking a question: an agent puts a question all of whose options carry descriptions, and the delivered answer carries the chosen option's label and description so the decision is unambiguous.
- **AC-4**: Asking a question: a question put by a working agent keeps that agent's turn suspended until an answer or a decline exists; the agent neither finishes its turn nor reports a default decision.
- **AC-5**: Multi-select questions: a multi-select question with three options delivers exactly the two options the owner chose, in the order offered, together with the owner's typed text.
- **AC-6**: Multi-select questions: a multi-select answer with nothing chosen and no own text is refused and the owner is asked again instead of an empty decision being delivered.
- **AC-7**: Several pending questions: several pending single- and multi-select questions are delivered as one ordered list, and each agent receives only the answer to its own question.
- **AC-8**: Access and outcome: an agent without the capability cannot put a question, no question of its making reaches the owner, and its work continues as before.
- **AC-9**: Access and outcome: a declined or unanswered question tells the asking agent that no decision was given, and the agent's report says so instead of proceeding.
- **AC-10**: Access and outcome: the owner and the asking agent can both see, in the conversation history, every question asked, the answer given or the decline, and which agent asked it.

## Work Packages

### 1. Structured single-select question with the owner's own words
- Asking a question: a granted agent can put a decision question to the owner consisting of a short prompt, an ordered set of ready-made options each carrying a label and a short description, and an always-available way for the owner to answer in their own words.
- Asking a question: a single-select question is answered by exactly one thing — one of the offered options or the owner's own text — and choosing an option discards a previously typed custom answer while typing a custom answer discards a previously chosen option.
- Asking a question: the answer delivered to the asking agent identifies the chosen option by its label, or states that the answer is the owner's own text, and carries that text exactly as the owner wrote it, with nothing else attached.
- Asking a question: an agent that puts a question suspends its own turn until an answer or a decline exists; it neither continues nor assumes a default decision meanwhile.
- Asking a question: an agent holding the capability puts a single-select question with three ready-made options and the owner's own words available; the answer delivered to that agent names the chosen option and the agent resumes with it.
- Asking a question: switching a single-select question between a chosen option and typed text leaves exactly one answer, and the delivered answer matches the owner's last choice.
- Asking a question: an agent puts a question all of whose options carry descriptions, and the delivered answer carries the chosen option's label and description so the decision is unambiguous.
- Asking a question: a question put by a working agent keeps that agent's turn suspended until an answer or a decline exists; the agent neither finishes its turn nor reports a default decision.

### 2. Multi-select answers with a free-text answer
- Multi-select questions: a multi-select question allows more than one of the offered options to be chosen at once and, in addition, the owner's own text.
- Multi-select questions: the delivered multi-select answer carries exactly the options the owner chose, in the order they were offered, plus the owner's own text when one was given, and never an option that was not chosen.
- Multi-select questions: a multi-select answer with nothing chosen and no own text is refused rather than delivered as a decision, and the owner is asked again.
- Multi-select questions: a multi-select question with three options delivers exactly the two options the owner chose, in the order offered, together with the owner's typed text.
- Multi-select questions: a multi-select answer with nothing chosen and no own text is refused and the owner is asked again instead of an empty decision being delivered.

### 3. Several pending questions as one ordered list
- Several pending questions: several pending questions are delivered together as an ordered list, the owner answers them one by one, and each answer reaches the asking agent attached to the question it answers.
- Several pending questions: an answer is never applied to a question other than the one the owner answered, whether the questions come from different agents or from the same agent at different times.
- Several pending questions: several pending single- and multi-select questions are delivered as one ordered list, and each agent receives only the answer to its own question.

### 4. Granted access, declined decisions and visibility of what was decided
- Access and outcome: only an agent that holds the question capability can put a question; an agent without it cannot put one and continues its work as it does today.
- Access and outcome: when a question is declined or left unanswered, the asking agent is told that no decision was given and does not proceed as though an answer existed.
- Access and outcome: the mechanism is generic — access is granted per agent, and an agent granted the capability later can use it without any change to the mechanism itself.
- Access and outcome: every question and its answer, including the declined case, remains visible in the conversation history together with the agent that asked, so both the owner and the agent can see what was decided.
- Access and outcome: an agent without the capability cannot put a question, no question of its making reaches the owner, and its work continues as before.
- Access and outcome: a declined or unanswered question tells the asking agent that no decision was given, and the agent's report says so instead of proceeding.
- Access and outcome: the owner and the asking agent can both see, in the conversation history, every question asked, the answer given or the decline, and which agent asked it.

## End-to-end Scope

—

## Scope Boundaries

- A generic mechanism for an agent to put a structured decision question to the owner.
- Single-select questions: ordered ready-made options with labels and descriptions, plus the owner's own words as an always-available alternative.
- A multi-select variant: more than one option chosen at once, plus the owner's own words.
- Several pending questions delivered as an ordered list and answered one by one.
- Delivery of each answer back to the agent that asked, attached to its own question.
- Per-agent granting of the capability, so only agents that need it can ask.
- Refusal of an empty multi-select answer and explicit reporting of a declined or unanswered question.
- Rendering questions, option lists, checkboxes or free-text forms in the terminal client; that is a separate client-side change.
- Slash-command entry, suggestion lists, paste handling, resize redraw and the client's project modes.
- Redesigning the approval gates, the staging and production human gates, reviews or release auditing.
- Building a general interview or survey framework beyond a decision question with options, free text, a multi-select variant and a list of pending questions.
- Changing which agents exist, what work they do, or how model access and the sandbox behave.

## Risks

- This change has no user-visible surface of its own: the mechanism becomes visible to the owner only once the terminal client renders questions, which is a later client-side change.
- The real-terminal proof of the question flow arrives with the later client-side change, so until then a regression here is noticed only by the behaviour of the product itself.
- The mechanism may drift into a general interview framework and delay the remaining client behaviours; the scope must stay at a decision question with options, free text, a multi-select variant and a list of pending questions.
- Question routing may be confused with the existing approval gates, so an answer meant for a decision could be mistaken for a release approval or the reverse.
- Per-agent granting may be under-specified in practice, leaving an agent that needs a decision unable to ask and falling back to guessing.
- An unanswered question that is never reported as declined could stall an agent indefinitely.
- The client-side rendering work depends on this contract, so an unstable answer shape forces rework there.

## Open Questions

- None.

## Assumptions

- The owner's answer travels back to the asking agent through the existing channel for agent messages, so this change introduces no new transport.
- A question carries a small number of options (a handful rather than dozens) with short labels and descriptions.
- In single-select mode a predefined option and a typed custom answer are mutually exclusive; in multi-select mode a typed answer coexists with the chosen options.
- Several pending questions are answered one by one before the asking agent continues, and the answers are delivered together once all of them exist.
- The planning agent and the product agent are the agents granted the capability in this release; other agents can be granted it later without changing the mechanism.
- An agent without the capability behaves as today: it continues, stops or escalates as it currently does.
- Declining or leaving a question unanswered is a legitimate outcome that must be reported to the agent rather than blocking it forever.

## Related Documents

- docs/program/decisions.md
- docs/engine-behaviour.md
- PLAN.md

## Revision History

- 1.0.0 — Initial specification of the structured agent question mechanism: single- and multi-select questions with free-text answers, several pending questions as a list, per-agent granting, and the owner's answer returned to the asking agent.
- 1.1.0 — Grouped requirements and acceptance into four cohesive work packages, one per behaviour set, and restated them as observable behaviour only.
- 1.2.0 — Gave every work package an explicit title.
