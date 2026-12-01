# Task Spec: Document the interactive session

## Document Information

| Field | Value |
|-------|-------|
| Feature | Document the interactive session |
| Project | — |
| Task | `20261201103656_document-the-interactive-session` |
| Plan | `20261201100841_forgel-code-interactive-agent-environmen` |
| Repository | `code` |
| Status | Specification |
| Version | 1.0.0 |
| Created | 2026-12-01T10:36:56+00:00 |
| Source | Plan `20261201100841_forgel-code-interactive-agent-environmen` |
| Author | Forgel requirements writer |

## Research

—

## Overview

The client now opens a continuous interactive session, but its public documentation still does not tell a reader what that session is or how it behaves: what the screen shows, how typing and editing work, how the agent's actions and proposed changes appear, how a change is confirmed, what happens to an interrupted answer or to text typed while an answer is being produced, and how a conversation continues after a restart. A reader meets an unfamiliar screen with no explanation and falls back to reading source code. An earlier framing of the surrounding work also treated the client's reporting of the agent's work as a dependency on something outside the product, which made it unachievable; the description must rest entirely on behavior the client itself exhibits.

**Outcome:** The product's public documentation describes the interactive session end to end for a reader who has never used the client: entering the session and the areas of the screen, editing, recall and multiline entry, how the agent's actions and their results appear, how a proposed change is shown and confirmed, how an interrupted answer and text typed during an answer are treated, how the conversation continues across restarts, and what the reader sees when the engine fails. The text is in the project's artifact language, states behavior rather than internal detail, stays inside the agreed slice of functionality, and is accepted by a person reading it.

## Product Intent

Forgel Code is a genuine interactive agent environment over the engine, functionally comparable to the reference terminal agent environment the owner named, rather than a one-stream ask-answer console. A product at that level has to explain itself to the person in front of the terminal: the documentation is part of the experience and must describe the session the owner actually meets.

## User Experience

A person who has just installed the client reads one description of the interactive session and understands what will appear on the screen, how to edit and recall what they type, how to enter several lines or paste a large block, what the agent is doing while it works, how a proposed change is presented and confirmed, what happens if they interrupt an answer or keep typing during one, and how to return to the same conversation after closing the client. Nothing in the text sends them to source code to find out how it behaves.

## Roadmap

—

## Goals

- The product's public documentation explains the interactive session to someone who has never used the client, from entering it to continuing a conversation after a restart.
- The documented screen, input, action display, diff confirmation, interruption handling, continuity and failure handling match what the client actually does.
- A reader can act on the documentation without reading source code.
- The documented scope stays inside the agreed functional slice of the reference environment.

## Non-Goals

- Changing how the product behaves, adding features or fixing product defects; this task is text only.
- Documenting advanced capabilities of the reference environment that lie outside the agreed functional slice, such as slash commands, permission modes, subagents, external tool integration or mouse support.
- Documenting how the engine is obtained, released or kept in step with the client; that belongs to its own work.
- Documenting internal structure, timings, runtime bounds, durations or a particular machine's setup.
- Promising behavior that exists only in an unpublished release, or presenting unimplemented behavior as available.
- Describing the client as calling the model, executing the sandbox, judging quality, reviewing or releasing; those stay in the engine.
- Rewriting the engine's documented interface beyond what the interactive session description needs.

## User Decisions

| ID | Decision | Source |
|----|----------|--------|
| — | The client is a thin interface over the engine's supported operations; model access, the sandbox, independent QA, review and release approval stay in the engine. | User decision log D-002 |
| — | The base non-interactive command surface stays in the engine; the separate client replaces the interactive chat mode. | User decision log D-003 |
| — | The client is named Forgel Code, follows a Pareto 20/80 scope and imports nothing from the engine. | User decision log D-004 |
| — | Forgel Code must become a full interactive agent environment like the reference terminal agent environment; the console utility with one input-output stream is explicitly rejected. | User decision log D-008 |
| — | The 20/80 requirement means a real slice of that functionality, not the roughly one percent delivered by prior console iterations. | User decision log D-009 |
| — | The client must provide non-linear input and output, keyboard handling such as arrows, unlimited input length and marked-up replies. | User decision log D-010 |
| — | The agent dialog must show tool calls and actions, diffs, marked-up replies and context/history, and must not be a single-threaded input-output loop. | User decision log D-011 |
| — | Forgel Code is a thin interface client over the engine; the non-interactive engine surface remains and the chat mode is what gets replaced. | User decision log D-012 |
| — | The client lives in the public repository named code in the organisation forgel-dev. | User decision log D-013 |
| — | The blocked release is replanned into ordered, independently verifiable tasks rather than left as one oversized task. | User decision log D-016 |
| — | The engine may be changed in this release where required to deliver the environment. | User decision log D-017 |

## Functional Requirements

- **FR-1**: The public documentation states that starting the client in a repository enters one continuous interactive session, that the same product can still be used non-interactively in scripts, and what a new user should expect the first time they start it.
- **FR-2**: The public documentation describes what the screen shows: an area for the dialog history, the current answer, an area for the work state and a line for input; that these areas do not overwrite one another; and that the history can be scrolled while the agent is working.
- **FR-3**: The public documentation describes how input works: moving the cursor with the arrow keys, editing within a line and across words, recalling text entered earlier, and where the reader's own words go when they submit them.
- **FR-4**: The public documentation describes entering several lines in one message, pasting a large block of text, and that a request is not truncated by a length limit.
- **FR-5**: The public documentation describes that each action the agent performs appears in the session in the order it happens, showing what the action was aimed at, what it returned and whether it is still running, succeeded or failed.
- **FR-6**: The public documentation describes that a change the agent proposes appears as a diff with added and removed content distinguishable, and that the owner confirms or rejects that change inside the session before it is applied.
- **FR-7**: The public documentation describes that an interrupted answer stays in the conversation marked as interrupted, and that a message typed while an answer is still being produced is accepted and handled right after the current answer.
- **FR-8**: The public documentation describes that the conversation and its context are kept, so that after restarting the client the earlier conversation is visible and a new message continues the same conversation.
- **FR-9**: The public documentation describes what the owner sees when the engine cannot be reached, refuses, takes too long or answers unusably: the session stays open and states what happened and what to do next, instead of ending the input flow.
- **FR-10**: Every statement in the described documentation matches the behavior the client actually exhibits, and nothing that is not available is presented as available.
- **FR-11**: The described documentation is written in the project's artifact language and contains no internal detail: no internal structure, timings, runtime bounds, durations or details of a particular machine's setup.
- **FR-12**: A reader can reach the description of the interactive session from the product documentation a new user reads first and can follow it without reading source code.
- **FR-13**: The described documentation stays inside the agreed functional slice, claims no capability the product does not have, and never presents the client as calling the model, judging quality, reviewing or releasing.

## User Stories

- As someone who has just installed the client, I want to read one description of the interactive session so that I can start it, type comfortably and understand what I am looking at without reading source code.
- As someone watching the agent work, I want the documentation to tell me how its actions and proposed changes appear and how I confirm a change so that I am not surprised by the screen.
- As someone who closes the client and comes back, I want the documentation to tell me how the conversation continues so that I can pick it up in the same context.

## Acceptance Criteria

- **AC-1**: By review: a reader who has never used the client can tell that starting it opens one continuous session, that scripted use remains available, and what to expect on first start.
- **AC-2**: By review: a reader can tell what each area of the screen shows and that the dialog history can be scrolled while the agent works.
- **AC-3**: By review: a reader can tell how to move the cursor, edit what they typed within a line and across words, and recall text entered earlier.
- **AC-4**: By review: a reader can tell how to enter several lines, paste a large block, and that a request will not be truncated.
- **AC-5**: By review: a reader can tell what an action entry shows about what the action was aimed at, what it returned and its state, and that actions appear in the order they happened.
- **AC-6**: By review: a reader can tell how a proposed change is presented as a diff with additions and removals distinguishable, and how to confirm or reject it inside the session.
- **AC-7**: By review: a reader can tell what happens to an answer they interrupt and to a message they type while an answer is being produced.
- **AC-8**: By review: a reader can tell that closing and reopening the client keeps the conversation and how to continue it in the same context.
- **AC-9**: By review: a reader can tell what the session shows when the engine cannot be reached or fails, and what to do next.
- **AC-10**: By review: no statement in the documentation is contradicted by the behavior the client actually exhibits, and nothing unavailable is presented as available.
- **AC-11**: By review: the documentation contains no internal detail about structure, timings or a particular machine and is written in the project's artifact language.
- **AC-12**: By review: the description of the interactive session is reachable from the product documentation a new user reads first and can be followed without reading source code.
- **AC-13**: By review: the documentation claims no capability outside the agreed functional slice and never presents the client as calling the model, judging quality, reviewing or releasing.

## Work Packages

### 1. Entering the session and what the screen shows
- The public documentation states that starting the client in a repository enters one continuous interactive session, that the same product can still be used non-interactively in scripts, and what a new user should expect the first time they start it.
- The public documentation describes what the screen shows: an area for the dialog history, the current answer, an area for the work state and a line for input; that these areas do not overwrite one another; and that the history can be scrolled while the agent is working.
- By review: a reader who has never used the client can tell that starting it opens one continuous session, that scripted use remains available, and what to expect on first start.
- By review: a reader can tell what each area of the screen shows and that the dialog history can be scrolled while the agent works.

### 2. Typing, editing and long input
- The public documentation describes how input works: moving the cursor with the arrow keys, editing within a line and across words, recalling text entered earlier, and where the reader's own words go when they submit them.
- The public documentation describes entering several lines in one message, pasting a large block of text, and that a request is not truncated by a length limit.
- By review: a reader can tell how to move the cursor, edit what they typed within a line and across words, and recall text entered earlier.
- By review: a reader can tell how to enter several lines, paste a large block, and that a request will not be truncated.

### 3. The agent's actions and proposed changes
- The public documentation describes that each action the agent performs appears in the session in the order it happens, showing what the action was aimed at, what it returned and whether it is still running, succeeded or failed.
- The public documentation describes that a change the agent proposes appears as a diff with added and removed content distinguishable, and that the owner confirms or rejects that change inside the session before it is applied.
- By review: a reader can tell what an action entry shows about what the action was aimed at, what it returned and its state, and that actions appear in the order they happened.
- By review: a reader can tell how a proposed change is presented as a diff with additions and removals distinguishable, and how to confirm or reject it inside the session.

### 4. Interruption, typing during an answer, and continuity
- The public documentation describes that an interrupted answer stays in the conversation marked as interrupted, and that a message typed while an answer is still being produced is accepted and handled right after the current answer.
- The public documentation describes that the conversation and its context are kept, so that after restarting the client the earlier conversation is visible and a new message continues the same conversation.
- By review: a reader can tell what happens to an answer they interrupt and to a message they type while an answer is being produced.
- By review: a reader can tell that closing and reopening the client keeps the conversation and how to continue it in the same context.

### 5. Failures and truthfulness of the text
- The public documentation describes what the owner sees when the engine cannot be reached, refuses, takes too long or answers unusably: the session stays open and states what happened and what to do next, instead of ending the input flow.
- Every statement in the described documentation matches the behavior the client actually exhibits, and nothing that is not available is presented as available.
- By review: a reader can tell what the session shows when the engine cannot be reached or fails, and what to do next.
- By review: no statement in the documentation is contradicted by the behavior the client actually exhibits, and nothing unavailable is presented as available.

### 6. Form, reach and honest scope
- The described documentation is written in the project's artifact language and contains no internal detail: no internal structure, timings, runtime bounds, durations or details of a particular machine's setup.
- A reader can reach the description of the interactive session from the product documentation a new user reads first and can follow it without reading source code.
- The described documentation stays inside the agreed functional slice, claims no capability the product does not have, and never presents the client as calling the model, judging quality, reviewing or releasing.
- By review: the documentation contains no internal detail about structure, timings or a particular machine and is written in the project's artifact language.
- By review: the description of the interactive session is reachable from the product documentation a new user reads first and can be followed without reading source code.
- By review: the documentation claims no capability outside the agreed functional slice and never presents the client as calling the model, judging quality, reviewing or releasing.

## Scope Boundaries

- Describing the interactive session in the product's public documentation as the owner experiences it, starting with entering the session and the areas of the screen.
- Describing input: cursor movement and editing, recalling earlier input, several lines in one message, pasting large blocks, and that a request is not truncated.
- Describing how each action the agent performs appears in the session, in order, with what it was aimed at, what came back and its state.
- Describing how a proposed change appears as a diff and how the owner confirms or rejects it inside the session before it is applied.
- Describing how an answer interrupted by the owner is treated and how a message typed while an answer is being produced is treated.
- Describing how the conversation and its context are kept so that a restart shows the earlier conversation and continues it.
- Describing what the owner sees when the engine cannot be reached, refuses, takes too long or answers unusably.
- Keeping the text accurate to the behavior the client actually exhibits, in the project's artifact language, and reachable from the documentation a new user reads first.
- Changing how the product behaves, adding features or fixing product defects; this task is text only.
- Documenting advanced capabilities of the reference environment that lie outside the agreed functional slice, such as slash commands, permission modes, subagents, external tool integration or mouse support.
- Documenting how the engine is obtained, released or kept in step with the client; that belongs to its own work.
- Documenting internal structure, timings, runtime bounds, durations or a particular machine's setup.
- Promising behavior that exists only in an unpublished release, or presenting unimplemented behavior as available.
- Describing the client as calling the model, executing the sandbox, judging quality, reviewing or releasing; those stay in the engine.
- Rewriting the engine's documented interface beyond what the interactive session description needs.

## Risks

- Over-promising: the text may describe behavior the client does not actually exhibit, making the documentation untrue and the result unacceptable; statements must track observable behavior and undelivered aspects must be reported instead of documented.
- The interactive behavior is still being delivered by sibling work in the same release, so the text can go stale between writing and acceptance and must be compared with the delivered session before acceptance.
- An unfocused or sprawling text makes judging it heavy and can end without a conclusion; the description must stay concrete and scoped.
- Drift into internal detail, which would make the text wrong after any change inside the product.
- Scope inflation by documenting advanced capabilities outside the agreed slice, misleading the reader about what the product does today.
- Ambiguity between confirming a change inside the session and the engine's own confirmation step; the description must make the owner's single decision unambiguous.

## Open Questions

- None.

## Assumptions

- The documentation a new user reads first is where the interactive session is described, so the description is reachable there rather than only in a separate document.
- An interrupted answer remains in the conversation marked as interrupted, and text typed during an answer is accepted and handled right after the current answer; the documentation states these as the recorded behavior for this release.
- The behavior described is the one delivered earlier in the same release; where an aspect is not delivered, it is reported as a gap instead of being documented as available.
- The established text about obtaining the client and about engine compatibility stays untouched except where the interactive session description refers to it.

## Related Documents

- README.md
- docs/engine-contract.md
- CHANGELOG.md

## Revision History

- 1.0.0 — Initial specification for the interactive-session documentation task in the client repository.
- 1.1.0 — Rewritten so the requirement rests only on the client's own observable behavior and documentation text; nothing depends on a work-reporting contract outside the product.
- 1.2.0 — Split into cohesive titled work packages with integer indices, and removed every command, path, identifier and runtime step from the specification.
- 1.3.0 — Removed process wording from the constraints so the specification states functional behavior only.
- 1.4.0 — Removed the remaining statements about how the documentation is judged, so the specification describes only what the text must contain and how it must behave for its reader.
