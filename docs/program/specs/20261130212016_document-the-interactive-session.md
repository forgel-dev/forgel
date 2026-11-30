# Task Spec: Document the interactive session

## Document Information

| Field | Value |
|-------|-------|
| Feature | Document the interactive session |
| Project | — |
| Task | `20261130212016_document-the-interactive-session` |
| Plan | `20261130205813_forgel-code-interactive-agent-environmen` |
| Repository | `code` |
| Status | Specification |
| Version | 1.0.0 |
| Created | 2026-11-30T21:20:16+00:00 |
| Source | Plan `20261130205813_forgel-code-interactive-agent-environmen` |
| Author | Forgel requirements writer |

## Research

—

## Overview

The client now runs one continuous interactive session instead of a single request answered by one printed block, but its user-facing description still reads as a console wrapper. A reader has no written account of what is on screen during a session, how a request is written and edited, how an answer arrives while the owner keeps working, how an answer is interrupted and how the session survives an engine that cannot answer, how the agent's actions and file changes are shown and confirmed, how answers appear as marked-up text, how the saved dialog is continued, and in which language the session speaks.

**Outcome:** The client's user-facing documentation presents the interactive session as the product a reader installs and runs: the regions visible at once, writing and editing a request with several lines and large pastes, an answer arriving while the owner types and interruptible, the session staying open when the engine cannot answer, every action shown in order with its target and result, file changes shown as diffs and confirmed or rejected inside the session, answers shown as marked-up rather than raw text, the saved dialog continued after a restart, and the language rule. The retained description of work done outside the session stays accurate beside it, and the text is judged by reading it.

## Product Intent

Forgel Code must be a real interactive agent environment on top of the Forgel engine, functionally comparable to Claude Code by the 20/80 principle — the key requirement every previous iteration failed to meet by shipping a different product, a linear ask-answer console utility. The engine and the client stay one installed pair; only the client is rebuilt.

## User Experience

A reader meets the client as one continuous session: the agent's answer appears as it arrives while the reader keeps reading and starts typing the next message, and can interrupt and refine the answer without waiting for it to end. Dialog history, the current answer and the input line with the work state live on screen at once. Input is edited like in a real terminal application — direction keys, cursor movement, line and word editing, history, several lines, pasting large blocks without loss or length limit. The reader sees which actions the agent performs, in which order and with what result, sees file changes as readable diffs and confirms or rejects them inside the interface, reads answers as marked-up text rather than raw characters, moves back through the saved dialog and continues in the same context.

## Roadmap

—

## Goals

- A reader learns from the documentation that the client is one continuous interactive session over the engine, not a console wrapper with one ask-answer flow.
- A reader learns what the session shows on screen at once and how the dialog, the current answer, the work state and the input line relate.
- A reader learns how a request is written and edited: cursor movement, editing at the cursor, recall of earlier requests, several lines and a pasted block without a length limit.
- A reader learns that an answer arrives while it is produced, that writing, moving through the dialog and interrupting are possible meanwhile, and what an interruption leaves behind.
- A reader learns how the agent's actions and file changes are shown and where a change is confirmed or rejected.
- A reader learns that answers appear as marked-up text rather than raw markup characters.
- A reader learns that the dialog is saved, can be moved through and is continued after a restart, and in which language the session speaks.
- A reader can tell how to enter and leave the session and which work stays an explicit separate operation.
- The documentation stays consistent with the client shipped in this release and is accepted on a reading of its text alone.

## Non-Goals

- Changing the behaviour of the client, the session or the engine; this task changes documentation only.
- Documenting behaviour the client does not provide in this release, including behaviour planned but not shipped.
- Reproducing another product's screen, wording, branding or keyboard map literally; the description covers the behaviour this client provides.
- Describing the engine's internal processing, its roles, its verification steps or its release handling beyond what the owner of the session sees and does.
- Restating formal requirements, acceptance criteria or internal design in the user-facing text.
- Pinning the wording down with an automated check; documentation is judged by reading it.
- Assigning a version, writing release notes or publishing anything; the release train owns versions and publication.
- Rewriting the installation and upgrade instructions beyond what is needed for the new description to read coherently beside them.

## User Decisions

| ID | Decision | Source |
|----|----------|--------|
| — | D-002: the client is a thin UI over the engine's parameterized commands; it does not call the model, read project files or run checks itself, and model access, the sandbox, independent QA, review and release approval stay in the engine. | User decision log, D-002, user, 2026-11-16 18:31 |
| — | D-003: the base parameterized command line stays in the engine; the separate client replaces the interactive chat mode. | User decision log, D-003, user, 2026-11-16 18:31 |
| — | D-004: the client's working name is Forgel Code; it is a Python client following a Pareto 20/80 scope and imports nothing from the engine. | User decision log, D-004, user accepted the proposal, 2026-11-16 18:34 |
| — | D-106: documentation is text and is verified by review; no test, guard or automated check reads a documentation file, and a documentation task has review-only checks. | Project instructions, FORGEL.md and AGENTS.md native rules |
| — | D-109: documentation states behaviour and contracts, never volatile implementation details such as internal structure, timings, runtime bounds, test durations or local environment. | Project instructions, FORGEL.md native rules |

## Functional Requirements

- **FR-1**: The client's user-facing documentation describes it as one continuous interactive session over the engine, in which the owner writes ordinary sentences and the agent's answer appears in the same session; it says plainly that this replaces the earlier use of the client as one request followed by one printed answer, and it states that the model, the sandbox, the independent verification, the review and the release approval stay in the engine and are not done by the client.
- **FR-2**: The documentation describes the screen of the session — the dialog history, the area of the answer being produced, the state of the work in progress and the line where the owner types — states that these regions are visible at the same time and do not overwrite one another, and states that the owner can move through the dialog.
- **FR-3**: The documentation describes how the owner writes a request: the cursor moves through the typed text with the direction keys, the text is edited at the cursor, requests already sent are recalled from the input history, and one request may hold several lines.
- **FR-4**: The documentation states that the length of a single request is not limited in practice and that a large block of text pasted at once reaches the agent unchanged instead of being truncated.
- **FR-5**: The documentation describes that the answer is shown while it is still being produced, that the owner can keep writing the next request and move through the dialog meanwhile, and that an answer in progress can be interrupted from the session; it states what the owner sees after an interruption and that the session continues afterwards.
- **FR-6**: The documentation describes what the owner sees when the engine cannot be reached or refuses a request: the session stays open, says what happened and what the owner can do next, and does not end the input flow.
- **FR-7**: The documentation describes that every action the agent performs during an answer is shown in the session in the order it happened, together with the thing it acted on and the result it returned, and that this record stays readable in the dialog afterwards.
- **FR-8**: The documentation describes file changes as diffs in which added and removed content are distinguishable, states that a change is confirmed or rejected by the owner inside the session before it is applied, says where that decision is taken and what each choice does, and — where the engine itself decides a change — says that the session shows that decision instead of promising a second confirmation.
- **FR-9**: The documentation describes that the agent's answers appear as marked-up text — headings, lists, emphasis, inline code, code blocks, tables and quotations distinguishable from plain characters — rather than as raw markup characters.
- **FR-10**: The documentation describes the saved dialog: the owner can move through it, it is still there after the client is restarted, and a later request continues the same conversation in the same context.
- **FR-11**: The documentation states which languages the session itself speaks and that the owner's own wording reaches the agent unaltered, so the answer comes back in the language the owner wrote in.
- **FR-12**: The documentation states how the owner enters the session, that the session is what the client provides when it is started without naming an operation, how the owner leaves it including while an answer is in progress, and what is on screen before the first request.
- **FR-13**: The documentation keeps the existing description of work done outside the session accurate beside the session description and states the difference between the two surfaces — which work is asked for as a sentence inside the session and which remains an explicit separate operation — so a reader is not led to expect that every operation is available as a sentence.

## User Stories

- As the owner who is about to install the client, I want to read what the session looks like and does before I start it, so that I know what to expect on screen instead of discovering a console wrapper.
- As the owner writing a long request, I want the documentation to tell me that pasting a large block and writing several lines are supported, so that I do not shorten what I need to say.
- As the owner waiting for an answer, I want to read that I can keep typing, move through the dialog and interrupt, so that I use the session the way it is meant to be used.
- As the owner reading an answer, I want to be told that replies arrive as formatted text, so that I know the session is readable rather than a stream of markup characters.
- As the owner reviewing the agent's work, I want to read how actions and file changes are shown and where I confirm or reject them, so that I know where my decision is expected.
- As the owner returning to the client later, I want to read that the dialog is saved and continued, so that I trust the session with work that spans more than one sitting.
- As a reader who also uses the client for scripted work, I want the description of work outside the session to stay accurate, so that I can tell which work is a sentence in the session and which is an explicit operation.

## Acceptance Criteria

- **AC-1**: Judged by review: a reader who has never started the client finds, before any reference to individual operations, a description of the session as the surface the client provides, naming what it shows and what the client does not do itself, and that description matches the client as delivered in this release.
- **AC-2**: Judged by review: the same part of the documentation names the regions visible at one time, states that they remain separate and do not overwrite one another, and states that the dialog can be moved through.
- **AC-3**: Judged by review: the description of writing a request covers cursor movement with the direction keys, editing at the cursor, recall of earlier requests, and several lines sent as one request.
- **AC-4**: Judged by review: the description states that a pasted block of text arrives unchanged and is not truncated, and that a single request has no practical length limit.
- **AC-5**: Judged by review: the reader learns that the answer appears while it is produced, that writing the next request, moving through the dialog and interrupting are possible before it finishes, and what the session shows after an interruption.
- **AC-6**: Judged by review: the description of an unreachable or refusing engine states that the session stays open, names what happened and what the owner can do next, and does not present the session as ended.
- **AC-7**: Judged by review: the reader learns that the agent's actions are listed in the order they happened with their target and result, and that the record remains readable in the dialog after the answer has ended.
- **AC-8**: Judged by review: diffs are described as showing added and removed content distinguishably, and the confirm-or-reject decision is described as taken inside the session before the change is applied, with where it is taken and what each choice does.
- **AC-9**: Judged by review: the documentation does not promise a second confirmation where the engine already takes the decision, and instead says the session shows that decision.
- **AC-10**: Judged by review: an answer holding a heading, a list, an emphasised phrase, an inline code span, a code block, a table and a quotation is described as appearing as marked-up text rather than as raw markup characters.
- **AC-11**: Judged by review: the reader learns that the dialog is saved, that it is still there after a restart of the client, and that a later request continues the earlier conversation in the same context.
- **AC-12**: Judged by review: the documentation states the languages the session itself speaks and that the owner's wording is passed on unaltered so the answer comes back in the owner's language.
- **AC-13**: Judged by review: the reader learns how the session is entered, that it is what the client provides when started without naming an operation, how it is left including while an answer is in progress, and what is on screen before the first request.
- **AC-14**: Judged by review: reading the session description together with the retained description of work done outside the session, a reader can tell which work is a sentence in the session and which stays an explicit separate operation, and the two descriptions do not contradict each other.
- **AC-15**: Judged by review: no part of the delivered text describes behaviour the client does not provide in this release, and no volatile implementation detail such as internal structure, timings, runtime bounds or local environment appears in it.

## Work Packages

### 1. The session as a product surface
- The client's user-facing documentation describes it as one continuous interactive session over the engine, in which the owner writes ordinary sentences and the agent's answer appears in the same session; it says plainly that this replaces the earlier use of the client as one request followed by one printed answer, and it states that the model, the sandbox, the independent verification, the review and the release approval stay in the engine and are not done by the client.
- The documentation describes the screen of the session — the dialog history, the area of the answer being produced, the state of the work in progress and the line where the owner types — states that these regions are visible at the same time and do not overwrite one another, and states that the owner can move through the dialog.
- Judged by review: a reader who has never started the client finds, before any reference to individual operations, a description of the session as the surface the client provides, naming what it shows and what the client does not do itself, and that description matches the client as delivered in this release.
- Judged by review: the same part of the documentation names the regions visible at one time, states that they remain separate and do not overwrite one another, and states that the dialog can be moved through.

### 2. Writing, editing and pasting a request
- The documentation describes how the owner writes a request: the cursor moves through the typed text with the direction keys, the text is edited at the cursor, requests already sent are recalled from the input history, and one request may hold several lines.
- The documentation states that the length of a single request is not limited in practice and that a large block of text pasted at once reaches the agent unchanged instead of being truncated.
- Judged by review: the description of writing a request covers cursor movement with the direction keys, editing at the cursor, recall of earlier requests, and several lines sent as one request.
- Judged by review: the description states that a pasted block of text arrives unchanged and is not truncated, and that a single request has no practical length limit.

### 3. Live answers, interruption and an engine that cannot answer
- The documentation describes that the answer is shown while it is still being produced, that the owner can keep writing the next request and move through the dialog meanwhile, and that an answer in progress can be interrupted from the session; it states what the owner sees after an interruption and that the session continues afterwards.
- The documentation describes what the owner sees when the engine cannot be reached or refuses a request: the session stays open, says what happened and what the owner can do next, and does not end the input flow.
- Judged by review: the reader learns that the answer appears while it is produced, that writing the next request, moving through the dialog and interrupting are possible before it finishes, and what the session shows after an interruption.
- Judged by review: the description of an unreachable or refusing engine states that the session stays open, names what happened and what the owner can do next, and does not present the session as ended.

### 4. Actions, file changes and confirmation
- The documentation describes that every action the agent performs during an answer is shown in the session in the order it happened, together with the thing it acted on and the result it returned, and that this record stays readable in the dialog afterwards.
- The documentation describes file changes as diffs in which added and removed content are distinguishable, states that a change is confirmed or rejected by the owner inside the session before it is applied, says where that decision is taken and what each choice does, and — where the engine itself decides a change — says that the session shows that decision instead of promising a second confirmation.
- Judged by review: the reader learns that the agent's actions are listed in the order they happened with their target and result, and that the record remains readable in the dialog after the answer has ended.
- Judged by review: diffs are described as showing added and removed content distinguishably, and the confirm-or-reject decision is described as taken inside the session before the change is applied, with where it is taken and what each choice does.
- Judged by review: the documentation does not promise a second confirmation where the engine already takes the decision, and instead says the session shows that decision.

### 5. Answers as marked-up text
- The documentation describes that the agent's answers appear as marked-up text — headings, lists, emphasis, inline code, code blocks, tables and quotations distinguishable from plain characters — rather than as raw markup characters.
- Judged by review: an answer holding a heading, a list, an emphasised phrase, an inline code span, a code block, a table and a quotation is described as appearing as marked-up text rather than as raw markup characters.

### 6. Saved dialog and language
- The documentation describes the saved dialog: the owner can move through it, it is still there after the client is restarted, and a later request continues the same conversation in the same context.
- The documentation states which languages the session itself speaks and that the owner's own wording reaches the agent unaltered, so the answer comes back in the language the owner wrote in.
- Judged by review: the reader learns that the dialog is saved, that it is still there after a restart of the client, and that a later request continues the earlier conversation in the same context.
- Judged by review: the documentation states the languages the session itself speaks and that the owner's wording is passed on unaltered so the answer comes back in the owner's language.

### 7. Entering, leaving and the boundary with explicit operations
- The documentation states how the owner enters the session, that the session is what the client provides when it is started without naming an operation, how the owner leaves it including while an answer is in progress, and what is on screen before the first request.
- The documentation keeps the existing description of work done outside the session accurate beside the session description and states the difference between the two surfaces — which work is asked for as a sentence inside the session and which remains an explicit separate operation — so a reader is not led to expect that every operation is available as a sentence.
- Judged by review: the reader learns how the session is entered, that it is what the client provides when started without naming an operation, how it is left including while an answer is in progress, and what is on screen before the first request.
- Judged by review: reading the session description together with the retained description of work done outside the session, a reader can tell which work is a sentence in the session and which stays an explicit separate operation, and the two descriptions do not contradict each other.
- Judged by review: no part of the delivered text describes behaviour the client does not provide in this release, and no volatile implementation detail such as internal structure, timings, runtime bounds or local environment appears in it.

## Scope Boundaries

- A user-facing description of the interactive session: what the owner sees on screen, how the dialog, the current answer, the work state and the input line coexist, and how the owner moves through the dialog.
- A description of the input surface: keyboard editing with cursor movement, editing at the cursor, recall of earlier requests, several lines in one request, and no limit on the length of a request including a pasted block.
- A description of how an answer arrives while it is produced, what the owner can do meanwhile, how an answer in progress is interrupted and what follows from interrupting it.
- A description of how the agent's actions are shown in order with their target and result, and how file changes are shown as diffs and confirmed or rejected inside the session.
- A description of how answers appear as marked-up text rather than raw characters.
- A description of the saved dialog: moving through it, its survival across a client restart, and continuing the same conversation in the same context.
- A description of the language the session itself speaks and of the owner's wording reaching the agent unaltered.
- A description of how the session is entered and left, and of the difference between work asked as a sentence inside the session and work that stays an explicit separate operation.
- Keeping the existing description of work done outside the session accurate beside the new description.
- Changing the behaviour of the client, the session or the engine; this task changes documentation only.
- Documenting behaviour the client does not provide in this release, including behaviour planned but not shipped.
- Reproducing another product's screen, wording, branding or keyboard map literally; the description covers the behaviour this client provides.
- Describing the engine's internal processing, its roles, its verification steps or its release handling beyond what the owner of the session sees and does.
- Restating formal requirements, acceptance criteria or internal design in the user-facing text.
- Pinning the wording down with an automated check; documentation is judged by reading it.
- Assigning a version, writing release notes or publishing anything; the release train owns versions and publication.
- Rewriting the installation and upgrade instructions beyond what is needed for the new description to read coherently beside them.

## Risks

- The interactive layer is being extended within the same release, so text written early can describe behaviour that changes before the release ships; the description must match the client that actually ships.
- An earlier attempt at this product shipped a console wrapper and was rejected for it; documentation that still reads like one request answered by one printed block would repeat that failure in prose even though the client no longer behaves that way.
- Describing internal structure, timings or limits of the session would violate the rule against volatile implementation detail and would age immediately.
- A reader can be misled where the session description and the retained description of work done outside the session disagree about where an operation is performed.
- Verifying the wording with an automated check would violate the project rule that documentation is judged by review, so the temptation to pin the text down that way must be resisted in this change.
- Similarity to another product is easy to claim and hard to judge; only behaviour this client actually provides may be stated, otherwise the reading rejects the result.
- Where the engine takes a decision itself, promising a client-side confirmation would describe a gate the session does not have.

## Open Questions

- None.

## Assumptions

- The interactive session is what the client provides when it is started without naming an operation; the existing non-interactive operations keep their current behaviour and their current description.
- Comparability with Claude Code means the behaviour and the on-screen layout described here, not a literal reproduction of another product's screen, wording or keyboard map.
- The engine already takes its own decision where a change needs confirmation, so the documentation says the session surfaces that decision rather than presenting a second, client-side gate.
- The saved dialog is kept by the client, which is why the documentation can state that a restart still shows the earlier conversation.
- Only the client is affected by this release; nothing about the engine's behaviour is described as new.
- Where the current installation and engine text already describes the released client, that part is left as it is apart from what the new session description needs to read coherently.

## Related Documents

- README.md
- docs/engine-contract.md
- FORGEL.md
- AGENTS.md
- docs/program/decisions.md
- docs/program/state.md

## Revision History

- 1.0.0 — 2026-11-30 — Initial specification: user-facing documentation of the interactive session, its input surface, live answer and interruption, action and diff display with in-session confirmation, saved context and language, and the boundary with work done outside the session.
- 1.1.0 — 2026-11-30 — Grouped requirements and acceptance into cohesive work packages of at most four acceptance criteria each; removed implementation detail; documentation remains judged by review only.
- 1.2.0 — 2026-11-30 — Every work package carries an explicit title.
- 1.3.0 — 2026-11-30 — Removed the remaining implementation wording from the constraints; added the marked-up-answer capability the conversation names, with its own requirement, acceptance criterion and work package.
