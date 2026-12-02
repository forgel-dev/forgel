# Task Spec: Release audit: The owner cannot rely on the installed client to show a streaming answer, accept

## Document Information

| Field | Value |
|-------|-------|
| Feature | Release audit: The owner cannot rely on the installed client to show a streaming answer, accept |
| Project | — |
| Task | `20261201231736_release-audit-the-owner-cannot-rely-on-t` |
| Plan | `` |
| Repository | `main` |
| Status | Specification |
| Version | 1.0.0 |
| Created | 2026-12-02T00:40:59+00:00 |
| Source | Plan `` |
| Author | Forgel requirements writer |

## Research

—

## Overview

The owner cannot rely on the delivered interactive environment. Nothing the project itself produces shows that an answer arrives while it is still being written, that the owner can keep typing and send while the agent works, that file changes are presented and decided, and that the conversation continues after the client is reopened. The only evidence offered so far was a screen inside an ordinary desktop terminal emulator — an environment the project neither controls nor can bound — so the behaviour could not be produced on demand or judged, and the release could not be closed on it.

**Outcome:** The interactive session itself produces every outcome the owner needs: an answer shown in pieces while it is still being written, a message accepted and run while another request is working, an ordered account of the actions taken, file changes presented with the lines they add and remove and decided inside the session, the conversation continuing after the session is reopened, and the session staying open through failure. All of it is usable by a caller that is not a terminal at all, and the project's own bounded, deterministic, offline verification exercises a whole session and fails when any of those outcomes is missing, so the evidence no longer depends on a terminal emulator or on a person reading a screen.

## Product Intent

Forgel Code must be a genuine interactive agent environment over the Forgel engine, functionally comparable to Claude Code by the 20/80 principle — a real working slice of that behaviour, not the roughly one percent delivered by earlier console iterations. The owner names the core of that slice: non-linear input and output instead of one linear request-answer flow, keyboard handling, unlimited input length, marked-up replies, visible tool calls and actions, diffs, and context and history. The engine owns the model, the sandbox, independent review and release approval; a client is a view over it. In this release the engine may be changed where required to deliver that environment.

## User Experience

The owner starts a request and the answer appears while it is still being written, so reading, scrolling and typing the next message happen in the same session rather than after a wait. A message typed while the agent works is not lost: it is taken and runs once the current answer ends. The owner can stop an answer in the middle and keep what was already shown. Each action the agent takes is visible as it happens, with what it acts on and how it ended. A change to project files appears with the lines it adds and removes, and the owner confirms or rejects it there and then; nothing is written before that decision. After reopening the client the earlier conversation is there and the next message continues it. If an answer cannot be obtained, the session stays open and says what happened and what to do next, instead of dropping the owner out of the input flow.

## Roadmap

—

## Goals

- Make the interactive session show an answer while it is being written, accept and later run a message submitted during a run, and let a running answer be stopped with what was already shown kept.
- Make every action of a request visible in order with its target and outcome, and make each file change a decidable presentation with the lines it adds and removes that writes nothing before the decision.
- Make the conversation and its context continue after the session is reopened, and make failure or interruption leave the session open with a stated cause.
- Make the whole interactive session usable by a caller that is not a terminal.
- Make the project's own bounded, deterministic, offline verification demonstrate all of it and fail when any part is missing.
- Keep non-interactive use working, and keep the engine the only place where model access, the sandbox, independent review and release approval live.

## Non-Goals

- The separate client's own screen, keyboard handling, marked-up rendering, packaging and publication; these belong to the client's own project.
- A pixel-identical reproduction of another product's interface.
- Moving model access, the sandbox, independent review or release approval out of the engine.
- Removing or changing the non-interactive way the product is used without interaction.
- Full feature parity beyond the agreed 20/80 slice in this milestone.
- Any evidence that depends on a desktop terminal emulator, a window system, a person reading a screen, or an open-ended inspection of a change.
- Any automated check that reads a documentation file.
- The previously invented machine-readable-failure work, which the owner cancelled.

## User Decisions

| ID | Decision | Source |
|----|----------|--------|
| — | The interactive client moves to a separate public repository in the same organization as the engine. | D-001 |
| — | The client is a thin UI over the engine's parameterized commands; it does not call the model, read project files or run checks. Model access, the sandbox, independent QA, review and release approval stay in the engine. | D-002 |
| — | The base parameterized command line stays in the engine; the separate client replaces the interactive chat mode. | D-003 |
| — | The client's working name is Forgel Code, Pareto 20/80 scope, importing nothing from the engine. | D-004 |
| — | The second repository is public and lives in the same organization as the first. | D-005 |
| — | Rework Forgel Code into a full interactive agent environment like Claude Code; the console utility with one input-output stream is explicitly rejected. | D-008 |
| — | The original 20/80 requirement means a real slice of Claude Code functionality, not the roughly one percent delivered by prior console iterations. | D-009 |
| — | The client must provide non-linear input and output, keyboard handling such as arrows, unlimited input length, and Markdown highlighting. | D-010 |
| — | The agent dialog must show tool calls and actions, diffs, Markdown-highlighted replies and context/history, and must not be a single-threaded input-output loop. | D-011 |
| — | Forgel Code is a thin UI client over the engine; the interactive mode is what gets replaced, not the non-interactive use. | D-012 |
| — | The previously invented machine-readable-failures requirement is cancelled; the recorded feature document is the source of truth. | D-015 |
| — | The blocked Forgel Code release must be replanned, repeatedly if necessary, rather than left as one oversized task. | D-016 |
| — | The Forgel engine may be changed in this release if that is required to deliver the Claude Code-level environment. | D-017 |

## Functional Requirements

- **FR-1**: R1 — An answer to a submitted message becomes readable in pieces, in the order it is produced, while the answer is still being written; the finished answer is never held back until it is complete.
- **FR-2**: R2 — A message submitted while a request is still running is accepted into the same session without discarding the running request, and its work begins after that request ends; nothing of the submitted message is lost.
- **FR-3**: R3 — A running answer can be stopped while it is still arriving; the part already shown is kept, the request is reported as interrupted, and the session stays usable for later messages.
- **FR-4**: R4 — A submitted message reaches the work exactly as written, line breaks and formatting included, and a request of several thousand characters is carried whole without truncation; an empty or blank message is refused instead of starting work.
- **FR-5**: R5 — Each action of a request is reported once, in the order it happened, with what it does, what it acts on, whether it is running, completed or failed, and the reason when it failed.
- **FR-6**: R6 — A request that would change the project's files writes nothing while it runs; it presents one change per affected file, naming the file, whether it is created, modified or deleted, and the lines it adds and removes, and states that the change waits for the owner's decision.
- **FR-7**: R7 — Confirming a presented change applies exactly what was shown and nothing of any other change; rejecting leaves the files as they were; a decision repeated afterwards reports its recorded outcome instead of changing anything a second time.
- **FR-8**: R8 — A request with an undecided change reports that it waits for confirmation instead of finishing; its undecided changes are kept with the conversation, are presented again when the session is reopened and can still be decided there; a message that arrives while a decision is outstanding waits and begins once the decision is settled.
- **FR-9**: R9 — When a session is reopened for the same project, the earlier conversation is available and the next message continues in that same context, with an earlier answer marked where only part of it was shown.
- **FR-10**: R10 — A request that fails or is interrupted ends with its own stated outcome, keeps the part of its answer already shown, leaves the session open, and does not prevent later messages from running.
- **FR-11**: R11 — When an answer cannot be obtained because the model cannot be reached, refuses, runs out of time or answers unusably, the session stays open and states what happened and what to do next instead of ending the input flow.
- **FR-12**: R12 — The whole interactive session is usable by a caller that is not a terminal — an ordinary program that submits messages, reads the ordered stream of answer pieces, actions and changes, and records decisions — with no terminal emulator, window or interactive console present at any point.
- **FR-13**: R13 — The project's own verification carries a whole session from a submitted message through a decided change to a reopened session, and fails when any of these outcomes is missing: an answer arriving while it is still being written, a message accepted and run while another request was working, actions reported in order, a file change presented and then confirmed or rejected, and the earlier conversation continuing after the session is reopened.
- **FR-14**: R14 — That verification is deterministic and self-contained: it needs no network, no paid model access, no terminal emulator and nothing from another project, and it reaches a clear pass or fail without waiting for a person.

## User Stories

- As the owner, I want the agent's answer to appear while it is being written, so that I read it as it happens instead of waiting for a finished block of text.
- As the owner, I want to keep typing and send my next message while the agent is working and to stop an answer in the middle, so that the session behaves like a conversation and not a series of rounds.
- As the owner, I want each action and each file change to be visible in order and decidable inside the session, so that I know what the agent did and control what happens to my files.
- As the owner, I want the conversation and any undecided change to still be there after I reopen the client, so that I can continue where I stopped.
- As a maintainer, I want the project's own offline verification to prove these outcomes and fail when one is missing, so that the result can be judged without a terminal emulator or a person reading a screen.

## Acceptance Criteria

- **AC-1**: A1 — Judged by the project's own verification. One request produces more than one piece in order, and a later piece is readable while the answer is still being produced rather than only after completion.
- **AC-2**: A2 — Judged by the project's own verification. A message submitted during a running request is accepted, its work starts after that request's outcome, and both outcomes are observable.
- **AC-3**: A3 — Judged by the project's own verification. Stopping a running request keeps the pieces already shown, reports the request as interrupted, and a message sent afterwards still runs.
- **AC-4**: A4 — Judged by the project's own verification. A multiline request of several thousand characters arrives unchanged with its formatting, and a blank message is refused without starting work.
- **AC-5**: A5 — Judged by the project's own verification. The actions of a request appear once each and in the order they happened, each with its target and, where it failed, the reason.
- **AC-6**: A6 — Judged by the project's own verification. While a change is undecided the project's files are unchanged, and the change states its file, its nature and the lines it adds and removes.
- **AC-7**: A7 — Judged by the project's own verification. Confirming applies exactly the shown change and no other, rejecting leaves the file as it was, and repeating a decision reports the recorded outcome without a second change.
- **AC-8**: A8 — Judged by the project's own verification. A request with an undecided change reports that it waits for confirmation, the change is presented again after the session is reopened and can still be decided there, and a message that arrived before the decision runs after it.
- **AC-9**: A9 — Judged by the project's own verification. After the session is reopened the earlier conversation is present and the next message continues in that context, with a partly shown earlier answer marked as such.
- **AC-10**: A10 — Judged by the project's own verification. A failed or interrupted request ends with its own outcome, keeps its readable part, and a following message runs in the same session.
- **AC-11**: A11 — Judged by the project's own verification. An unreachable, refusing, timing-out or unusable answer leaves the session open with a stated cause, and the next message still runs.
- **AC-12**: A12 — Judged by the project's own verification. A whole session is carried by a plain program that only submits messages, reads the stream and records decisions, with no terminal emulator, window or interactive console present.
- **AC-13**: A13 — Judged by reading. The project's verification asserts each of the five named outcomes specifically enough that removing any one of them makes it fail, and it works from machine-produced evidence rather than from a person reading a screen or from an open-ended inspection of a change.
- **AC-14**: A14 — Judged by the project's own verification. It reaches its end without network access, paid model access or a terminal emulator, and finishes with an unambiguous pass or fail on its own.

## Work Packages

### 1. Live answer, live input and interruption
- R1 — An answer to a submitted message becomes readable in pieces, in the order it is produced, while the answer is still being written; the finished answer is never held back until it is complete.
- R2 — A message submitted while a request is still running is accepted into the same session without discarding the running request, and its work begins after that request ends; nothing of the submitted message is lost.
- R3 — A running answer can be stopped while it is still arriving; the part already shown is kept, the request is reported as interrupted, and the session stays usable for later messages.
- R4 — A submitted message reaches the work exactly as written, line breaks and formatting included, and a request of several thousand characters is carried whole without truncation; an empty or blank message is refused instead of starting work.
- A1 — Judged by the project's own verification. One request produces more than one piece in order, and a later piece is readable while the answer is still being produced rather than only after completion.
- A2 — Judged by the project's own verification. A message submitted during a running request is accepted, its work starts after that request's outcome, and both outcomes are observable.
- A3 — Judged by the project's own verification. Stopping a running request keeps the pieces already shown, reports the request as interrupted, and a message sent afterwards still runs.
- A4 — Judged by the project's own verification. A multiline request of several thousand characters arrives unchanged with its formatting, and a blank message is refused without starting work.

### 2. Actions and file changes with decisions
- R5 — Each action of a request is reported once, in the order it happened, with what it does, what it acts on, whether it is running, completed or failed, and the reason when it failed.
- R6 — A request that would change the project's files writes nothing while it runs; it presents one change per affected file, naming the file, whether it is created, modified or deleted, and the lines it adds and removes, and states that the change waits for the owner's decision.
- R7 — Confirming a presented change applies exactly what was shown and nothing of any other change; rejecting leaves the files as they were; a decision repeated afterwards reports its recorded outcome instead of changing anything a second time.
- R8 — A request with an undecided change reports that it waits for confirmation instead of finishing; its undecided changes are kept with the conversation, are presented again when the session is reopened and can still be decided there; a message that arrives while a decision is outstanding waits and begins once the decision is settled.
- A5 — Judged by the project's own verification. The actions of a request appear once each and in the order they happened, each with its target and, where it failed, the reason.
- A6 — Judged by the project's own verification. While a change is undecided the project's files are unchanged, and the change states its file, its nature and the lines it adds and removes.
- A7 — Judged by the project's own verification. Confirming applies exactly the shown change and no other, rejecting leaves the file as it was, and repeating a decision reports the recorded outcome without a second change.
- A8 — Judged by the project's own verification. A request with an undecided change reports that it waits for confirmation, the change is presented again after the session is reopened and can still be decided there, and a message that arrived before the decision runs after it.

### 3. Continuity and survival of failure
- R9 — When a session is reopened for the same project, the earlier conversation is available and the next message continues in that same context, with an earlier answer marked where only part of it was shown.
- R10 — A request that fails or is interrupted ends with its own stated outcome, keeps the part of its answer already shown, leaves the session open, and does not prevent later messages from running.
- R11 — When an answer cannot be obtained because the model cannot be reached, refuses, runs out of time or answers unusably, the session stays open and states what happened and what to do next instead of ending the input flow.
- A9 — Judged by the project's own verification. After the session is reopened the earlier conversation is present and the next message continues in that context, with a partly shown earlier answer marked as such.
- A10 — Judged by the project's own verification. A failed or interrupted request ends with its own outcome, keeps its readable part, and a following message runs in the same session.
- A11 — Judged by the project's own verification. An unreachable, refusing, timing-out or unusable answer leaves the session open with a stated cause, and the next message still runs.

### 4. Terminal-free use and its demonstration
- R12 — The whole interactive session is usable by a caller that is not a terminal — an ordinary program that submits messages, reads the ordered stream of answer pieces, actions and changes, and records decisions — with no terminal emulator, window or interactive console present at any point.
- R13 — The project's own verification carries a whole session from a submitted message through a decided change to a reopened session, and fails when any of these outcomes is missing: an answer arriving while it is still being written, a message accepted and run while another request was working, actions reported in order, a file change presented and then confirmed or rejected, and the earlier conversation continuing after the session is reopened.
- R14 — That verification is deterministic and self-contained: it needs no network, no paid model access, no terminal emulator and nothing from another project, and it reaches a clear pass or fail without waiting for a person.
- A12 — Judged by the project's own verification. A whole session is carried by a plain program that only submits messages, reads the stream and records decisions, with no terminal emulator, window or interactive console present.
- A13 — Judged by reading. The project's verification asserts each of the five named outcomes specifically enough that removing any one of them makes it fail, and it works from machine-produced evidence rather than from a person reading a screen or from an open-ended inspection of a change.
- A14 — Judged by the project's own verification. It reaches its end without network access, paid model access or a terminal emulator, and finishes with an unambiguous pass or fail on its own.

## Scope Boundaries

- An answer becoming readable in pieces while it is still being produced.
- A message submitted while a request is running being accepted and run afterwards.
- Stopping a running answer and keeping the part already shown.
- A submitted message arriving whole, with its formatting and any practical length, and a blank one being refused.
- Each action of a request reported in order with its target, its state and the reason when it failed.
- File changes of a request presented per file with the lines they add and remove, waiting for the owner's decision.
- Confirming or rejecting a change with exactly the shown effect, and a repeated decision reporting its recorded outcome.
- A request waiting on a change decision saying so, keeping its undecided changes across a reopened session, and holding messages that arrive before the decision.
- The conversation and its context continuing after the session is reopened.
- Failure and interruption leaving the session open and usable.
- The whole interactive session being usable by a caller that is not a terminal.
- The project's own bounded, deterministic, offline verification of a whole session that fails when any of these outcomes is missing.
- Keeping non-interactive use working.
- The separate client's own screen, keyboard handling, marked-up rendering, packaging and publication; these belong to the client's own project.
- A pixel-identical reproduction of another product's interface.
- Moving model access, the sandbox, independent review or release approval out of the engine.
- Removing or changing the non-interactive way the product is used without interaction.
- Full feature parity beyond the agreed 20/80 slice in this milestone.
- Any evidence that depends on a desktop terminal emulator, a window system, a person reading a screen, or an open-ended inspection of a change.
- Any automated check that reads a documentation file.
- The previously invented machine-readable-failure work, which the owner cancelled.

## Risks

- Repeating the previous failure: the work could settle for showing that messages and events exist rather than that the interaction happens; the terminal-free and demonstration requirements exist to reject that outcome.
- Buffering: an answer could be produced in full and only then split into pieces, satisfying a shallow check while giving the owner no live answer; a later piece must be observable before the answer is complete.
- A demonstration that still passes when a behaviour is deleted is worthless; how specific each assertion is has to be judged by reading, and it is the only outcome judged that way.
- Evidence that is large or tries to cover everything at once has previously been left without a verdict; a demonstration producing such material would repeat that.
- Piece-wise delivery, concurrent input and interruption depend on timing; a demonstration that is not carefully controlled may be unstable, and an unstable demonstration is worse than none.
- Very long answers, many actions in one request and large pasted messages can make a bounded demonstration slow or unstable.
- Changing the engine to deliver these outcomes can break non-interactive use or the expectations the separate client already has about a conversation.
- Framing the work as comparable to another product invites expansion beyond the agreed slice, which would postpone a deliverable result again.
- The client's own display work lies outside this work, so a fully proven engine side can still look unfinished to the owner until the client shows it.

## Open Questions

- None.

## Assumptions

- The engine already holds one long-lived conversation per project; this work closes the gap between what that conversation promises and what can be shown to happen.
- The outcomes can be demonstrated without paid model access, because an answer may be supplied locally.
- An answer handed over in one piece only after it is complete does not satisfy the live-answer outcome, even though it is technically an answer.
- Reopening a session means a fresh session for the same project continuing the same conversation, which must find the earlier dialogue and any undecided change.
- The agreed 20/80 slice is the daily loop the owner named: a live answer, live input, visible actions, decidable file changes, marked-up reply content and stored context.
- The separate client's own screen, keyboard handling and marked-up rendering lie outside this work; the engine side provides the content such a client displays.
- Where the product already asks the owner to confirm a file change, the session surfaces that same decision rather than adding a second one.
- Verification outcomes, not a recorded screen, are the evidence relied on; a recording is supporting material at most.

## Related Documents

- docs/engine-behaviour.md
- docs/engine-behaviour-audit.md
- docs/program/decisions.md
- docs/program/state.md
- PLAN.md

## Revision History

- 1.0.0 — initial specification: live answer, live input, actions and file changes, continuity, judged against a desktop terminal session.
- 1.1.0 — the dependence on an ordinary desktop terminal emulator is removed because that environment is external, undocumented and cannot be produced or bounded; the specification now states the outcomes the owner must get, requires them to be usable by a caller that is not a terminal, and makes the project's own deterministic, offline, terminal-free verification demonstrate every one of them and fail when any is missing.
- 1.2.0 — requirements, acceptance and the surrounding text restated as behaviour only with implementation detail removed, grouped into four cohesive work packages each covering no more than four acceptance criteria.
- 1.3.0 — every work package carries a title.
- 1.4.0 — the constraint on document language restated without any integration step, and the remaining constraint and non-goal wording stripped of implementation terms.
