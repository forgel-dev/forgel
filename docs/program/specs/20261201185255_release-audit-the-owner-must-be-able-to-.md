# Task Spec: Release audit: The owner must be able to rely on the delivered session to stream answers, accep

## Document Information

| Field | Value |
|-------|-------|
| Feature | Release audit: The owner must be able to rely on the delivered session to stream answers, accep |
| Project | — |
| Task | `20261201185255_release-audit-the-owner-must-be-able-to-` |
| Plan | `` |
| Repository | `main` |
| Status | Specification |
| Version | 1.0.0 |
| Created | 2026-12-01T18:55:00+00:00 |
| Source | Plan `` |
| Author | Forgel requirements writer |

## Research

—

## Overview

The delivered Forgel Code environment is meant to be an interactive agent session, but the delivered pair does not demonstrate that the session streams an answer, accepts new input while the agent works, shows actions with their results, presents file changes and lets the person decide on them inside the session, keeps the conversation across a restart, or survives an engine failure. Each of those behaviours is what makes the environment an agent session rather than a console wrapper, so a regression in any of them would ship unnoticed.

**Outcome:** The engine's interactive session genuinely produces the behaviours the environment depends on — an answer appearing before it is finished, a message taken while the agent works, actions reported in order with target and outcome, proposed file changes decided once inside the session, the conversation preserved across a restart, and failures that keep the session open — and bounded evidence of that behaviour for the whole delivered pair is recorded with the project, so a regression is caught before publication instead of after it.

## Product Intent

Forgel Code must be a real interactive agent environment on top of the Forgel engine, functionally comparable to Claude Code by the 20/80 principle: a real working slice of that behaviour, not the roughly one percent delivered by the previous console iterations. Forgel Code remains the thin UI over the engine; the engine remains the execution harness that owns model access, the sandbox, independent QA, review and release approval, and the non-interactive command surface stays for scripts. In this release the engine may be changed where that is required to deliver the environment.

## User Experience

The owner enters one continuous terminal session instead of a request-response loop. The answer appears as it is produced while the owner reads, scrolls and keeps typing; the next message is taken without waiting and answered when the current answer ends; an answer can be interrupted and stays visible as interrupted. Actions the agent takes appear in the order they happen, with what they work on and how they ended. A proposed change to project files is shown before it is applied, with the file named and added and removed content distinguishable, and the owner accepts or rejects it inside the session. After restarting, the earlier conversation is there and a new message continues it. If the engine cannot be reached, refuses, is slow or answers unreadably, the session stays open and says what happened and what to do next.

## Roadmap

—

## Goals

- Make the interactive session genuinely deliver the behaviours the environment depends on: answers arriving in pieces, input accepted during work, actions reported in order with outcomes, proposed changes presented and decided once inside the session, context preserved across a restart, and failures that keep the session open.
- Make that behaviour observable end to end in one continuous session, so the delivered environment is demonstrated as a whole rather than as fragments.
- Record bounded evidence with the project that names what was observed for each behaviour, so a regression is caught before publication and a reviewer reaches a verdict without unbounded inspection.
- Keep the engine as the harness that owns model access, sandbox, QA, review and release approval, and keep the non-interactive command surface working for scripts.

## Non-Goals

- The terminal screen work itself: arrow keys, cursor movement, line and word editing, input history, multiline editing, separate screen regions, scrollback rendering and visual markup highlighting. That is the presentation layer's own work and is not repeated here.
- A pixel-identical reproduction of any reference terminal application; comparability is behavioural and functional.
- Moving model access, sandbox execution, independent QA, review or release approval out of the engine, or making the engine depend on a presentation layer.
- Removing or changing the non-interactive command surface used by scripts.
- The cancelled machine-readable-failures work; it is not part of this milestone.
- Any new process step, gate or approval; the recorded task lifecycle and release rules stay as they are.
- Publication or deployment: those stages belong to the process, not to this work.
- Automated checks over written documentation.

## User Decisions

| ID | Decision | Source |
|----|----------|--------|
| — | The client is a thin UI over the engine; model access, the sandbox, independent QA, review and release approval stay in the engine. | D-002, user decision log |
| — | The non-interactive command line stays in the engine; the separate client replaces the interactive chat mode. | D-003, user decision log |
| — | Forgel Code is reworked into a full interactive agent environment like Claude Code; the existing console utility with one input-output stream is explicitly rejected. | D-008, owner quotation in the user decision log |
| — | The original 20/80 requirement means a real slice of Claude Code functionality, not the roughly one percent delivered by prior console iterations. | D-009, owner quotation in the user decision log |
| — | The agent dialog must show tool calls and actions, file changes, highlighted replies and context/history, and must not be a single-threaded input-output loop. | D-011, owner quotation in the user decision log |
| — | The blocked Forgel Code release must be replanned into small independently verifiable tasks rather than left as one oversized task. | D-016, owner requests in the user decision log |
| — | The Forgel engine may be changed in this release where that is required to deliver the Claude Code-level environment. | D-017, owner decision in the user decision log |
| — | The previously invented machine-readable-failures requirement is cancelled and is not part of this milestone. | D-015, user decision log |

## Functional Requirements

- **FR-1**: While work on a request is in progress in an interactive session, the answer is delivered in successive pieces as it is produced, so the person reads text that grows before the answer is complete.
- **FR-2**: The end of an answer is reported separately from its pieces, so a finished answer is distinguishable from one that is still arriving.
- **FR-3**: An answer in progress can be interrupted from the session; delivery of that answer stops, the part already delivered stays readable and is marked as interrupted, and the session stays ready for the next request.
- **FR-4**: A request submitted while an answer is in progress is accepted, kept, and handled after the answer in progress ends, in the order the messages were submitted.
- **FR-5**: A request is accepted without truncation and without a size limit: multi-line text, large pasted blocks and long single paragraphs reach the work unchanged, with their line breaks and formatting intact.
- **FR-6**: Every action taken while producing an answer is reported to the session at the moment it begins, in the order it happens, naming what it works on.
- **FR-7**: Each action's outcome is reported when the action finishes — completed, failed, or still in progress — so the state of the work is readable while the answer is still being produced.
- **FR-8**: A failed action does not end the session: the failure is reported, and either the answer continues or the session states why it stopped and what can be done next.
- **FR-9**: Actions and their outcomes stay in the recorded conversation in the order they happened, readable later beside the answer they belong to.
- **FR-10**: A change to project files proposed during a session is presented in the session before it is applied, with the file it applies to named and with added and removed content distinguishable.
- **FR-11**: A proposed change is applied only after a decision is recorded from the session; accepting applies it, rejecting leaves the file content as it was, and either outcome is stated in the session.
- **FR-12**: A decision is applied exactly once for a proposed change, so recording the same decision again neither applies nor discards it a second time.
- **FR-13**: When one answer proposes several changes, each is presented and decided on its own, and the session states the outcome of each.
- **FR-14**: The conversation of a session — the person's messages, the answers, the reported actions and the recorded change decisions — is preserved and readable again after a restart.
- **FR-15**: A new message after a restart continues the same conversation: it is answered with the earlier dialog in view and is appended to the same history without altering earlier entries.
- **FR-16**: When the work behind a session is unreachable, refuses, takes too long, or produces an answer that cannot be read, the session stays open, states what happened and what can be done next, and the earlier dialog remains intact.
- **FR-17**: After such a failure the session accepts the next message and answers it normally once the work behind it responds again.
- **FR-18**: The whole set of behaviours above is produced in one continuous interactive session over a project, so the delivered environment is demonstrated as a whole rather than as separate fragments.
- **FR-19**: The demonstration's evidence is recorded with the project and is bounded: for each behaviour it names what was observed, so a reviewer reaches a verdict from the recorded result rather than from an unbounded inspection of the change.

## User Stories

- As the owner, I want the answer to appear while it is being produced so that I can read and react instead of waiting for a finished block.
- As the owner, I want to keep typing and submit my next message while the agent is working so that a session feels like a conversation rather than a queue of prompts.
- As the owner, I want to see each action the agent takes, with its target and result, so that I know what it is doing to my project while it works.
- As the owner, I want proposed changes to my files shown and decided inside the session so that nothing is applied without my knowledge and a mistake can be refused.
- As the owner, I want the conversation preserved across a restart so that I can pick up the same work in the same context.
- As the owner, I want a failure to leave the session open and explained so that one engine problem does not end my work.
- As a reviewer, I want bounded evidence naming what was observed for each behaviour so that I can reach a verdict on the released environment without inspecting the whole change.

## Acceptance Criteria

- **AC-1**: A request whose work takes time shows text appearing in successive pieces before the answer is complete, and the finished answer contains everything that was delivered piece by piece.
- **AC-2**: No piece of an answer arrives after that answer's end has been reported.
- **AC-3**: After an interruption the partial text remains readable and is marked interrupted, and the next request is answered normally.
- **AC-4**: A message submitted while an answer is in progress is answered after that answer ends, in submission order, with nothing lost and nothing merged into the earlier answer.
- **AC-5**: A multi-line request of several thousand characters is worked on exactly as submitted and reads back unaltered in the recorded conversation.
- **AC-6**: Two requests differing only in size are handled the same way, with no rejection and no shortening because of length.
- **AC-7**: While an answer is produced, each action appears as it begins, naming its target, in the order it happened.
- **AC-8**: Each action's reported state moves to its outcome, and failed actions are distinguishable from completed ones and from those still running.
- **AC-9**: A failed action is reported without ending the session, and the session either continues the answer or states the reason it stopped and the next step.
- **AC-10**: Reported actions and their outcomes are readable in the recorded conversation in their original order, beside the answer they belong to.
- **AC-11**: A proposed change appears in the session before it is applied, naming the file, with added and removed content distinguishable.
- **AC-12**: Nothing in the project files changes until a decision is recorded; accepting applies the change, rejecting leaves the file content as it was, and the session states which happened.
- **AC-13**: Recording the same decision twice leaves the file content the same as after the first decision.
- **AC-14**: Several changes proposed by one answer are each presented and decided separately, with an outcome stated for each.
- **AC-15**: After a restart the earlier conversation is readable in its original order, including messages, answers, reported actions and recorded change decisions.
- **AC-16**: A message sent after a restart is answered in the same context and appended to the same history, with the earlier entries unchanged.
- **AC-17**: Earlier history stays readable while a new answer is being produced.
- **AC-18**: A failure of unreachability, refusal, excessive delay or an unreadable answer leaves the session open with the earlier dialog intact and states both the cause and the next step.
- **AC-19**: After such a failure the next message is accepted and answered normally.
- **AC-20**: One continuous session exercises, in order: an answer arriving in pieces, a message submitted during that answer, an interruption, actions shown with their outcomes, one proposed file change accepted and another rejected, and a restart followed by a continuation, with the results recorded.
- **AC-21**: For every behaviour above the recorded result names what was observed, so a reviewer can reach a verdict without inspecting the change set without limit.
- **AC-22**: A regression in any of these behaviours makes the project's own verification fail or its recorded evidence show the missing behaviour, instead of passing unnoticed.

## Work Packages

### 1. Incremental answer delivery and interruption
- While work on a request is in progress in an interactive session, the answer is delivered in successive pieces as it is produced, so the person reads text that grows before the answer is complete.
- The end of an answer is reported separately from its pieces, so a finished answer is distinguishable from one that is still arriving.
- An answer in progress can be interrupted from the session; delivery of that answer stops, the part already delivered stays readable and is marked as interrupted, and the session stays ready for the next request.
- A request whose work takes time shows text appearing in successive pieces before the answer is complete, and the finished answer contains everything that was delivered piece by piece.
- No piece of an answer arrives after that answer's end has been reported.
- After an interruption the partial text remains readable and is marked interrupted, and the next request is answered normally.

### 2. Messages accepted during work, without a length limit
- A request submitted while an answer is in progress is accepted, kept, and handled after the answer in progress ends, in the order the messages were submitted.
- A request is accepted without truncation and without a size limit: multi-line text, large pasted blocks and long single paragraphs reach the work unchanged, with their line breaks and formatting intact.
- A message submitted while an answer is in progress is answered after that answer ends, in submission order, with nothing lost and nothing merged into the earlier answer.
- A multi-line request of several thousand characters is worked on exactly as submitted and reads back unaltered in the recorded conversation.
- Two requests differing only in size are handled the same way, with no rejection and no shortening because of length.

### 3. Actions reported in order with their outcomes, and kept in the conversation
- Every action taken while producing an answer is reported to the session at the moment it begins, in the order it happens, naming what it works on.
- Each action's outcome is reported when the action finishes — completed, failed, or still in progress — so the state of the work is readable while the answer is still being produced.
- A failed action does not end the session: the failure is reported, and either the answer continues or the session states why it stopped and what can be done next.
- Actions and their outcomes stay in the recorded conversation in the order they happened, readable later beside the answer they belong to.
- While an answer is produced, each action appears as it begins, naming its target, in the order it happened.
- Each action's reported state moves to its outcome, and failed actions are distinguishable from completed ones and from those still running.
- A failed action is reported without ending the session, and the session either continues the answer or states the reason it stopped and the next step.
- Reported actions and their outcomes are readable in the recorded conversation in their original order, beside the answer they belong to.

### 4. Proposed file changes presented and decided once inside the session
- A change to project files proposed during a session is presented in the session before it is applied, with the file it applies to named and with added and removed content distinguishable.
- A proposed change is applied only after a decision is recorded from the session; accepting applies it, rejecting leaves the file content as it was, and either outcome is stated in the session.
- A decision is applied exactly once for a proposed change, so recording the same decision again neither applies nor discards it a second time.
- When one answer proposes several changes, each is presented and decided on its own, and the session states the outcome of each.
- A proposed change appears in the session before it is applied, naming the file, with added and removed content distinguishable.
- Nothing in the project files changes until a decision is recorded; accepting applies the change, rejecting leaves the file content as it was, and the session states which happened.
- Recording the same decision twice leaves the file content the same as after the first decision.
- Several changes proposed by one answer are each presented and decided separately, with an outcome stated for each.

### 5. Conversation preserved and continued across a restart
- The conversation of a session — the person's messages, the answers, the reported actions and the recorded change decisions — is preserved and readable again after a restart.
- A new message after a restart continues the same conversation: it is answered with the earlier dialog in view and is appended to the same history without altering earlier entries.
- After a restart the earlier conversation is readable in its original order, including messages, answers, reported actions and recorded change decisions.
- A message sent after a restart is answered in the same context and appended to the same history, with the earlier entries unchanged.
- Earlier history stays readable while a new answer is being produced.

### 6. Failures keep the session open and explained
- When the work behind a session is unreachable, refuses, takes too long, or produces an answer that cannot be read, the session stays open, states what happened and what can be done next, and the earlier dialog remains intact.
- After such a failure the session accepts the next message and answers it normally once the work behind it responds again.
- A failure of unreachability, refusal, excessive delay or an unreadable answer leaves the session open with the earlier dialog intact and states both the cause and the next step.
- After such a failure the next message is accepted and answered normally.

### 7. One continuous session, with bounded recorded evidence
- The whole set of behaviours above is produced in one continuous interactive session over a project, so the delivered environment is demonstrated as a whole rather than as separate fragments.
- The demonstration's evidence is recorded with the project and is bounded: for each behaviour it names what was observed, so a reviewer reaches a verdict from the recorded result rather than from an unbounded inspection of the change.
- One continuous session exercises, in order: an answer arriving in pieces, a message submitted during that answer, an interruption, actions shown with their outcomes, one proposed file change accepted and another rejected, and a restart followed by a continuation, with the results recorded.
- For every behaviour above the recorded result names what was observed, so a reviewer can reach a verdict without inspecting the change set without limit.
- A regression in any of these behaviours makes the project's own verification fail or its recorded evidence show the missing behaviour, instead of passing unnoticed.

## Scope Boundaries

- Answers in the interactive session are delivered piece by piece while they are produced, with the end of an answer distinguishable from a still-arriving one.
- A message submitted while an answer is in progress is accepted, kept and handled after that answer, in submission order.
- Requests reach the work unchanged: multi-line text, large pasted blocks and long single paragraphs are not truncated and no size limit is imposed.
- Actions taken while producing an answer are reported as they begin, in order, naming their target, and their outcome is reported when they finish.
- A failed action is reported without ending the session.
- Reported actions and outcomes stay in the recorded conversation next to the answer they belong to.
- A proposed change to project files is presented in the session before it is applied, with the file named and added and removed content distinguishable.
- A proposed change is applied only after a decision recorded from the session, applied exactly once, and the outcome is stated in the session.
- The conversation of a session — messages, answers, reported actions and recorded change decisions — is preserved and continues in the same context after a restart.
- Engine failure of any kind leaves the session open with the cause and the next step stated, and later messages are still handled.
- The whole set of behaviours is exercised end to end in one continuous session, and bounded evidence naming what was observed for each behaviour is recorded with the project.
- The terminal screen work itself: arrow keys, cursor movement, line and word editing, input history, multiline editing, separate screen regions, scrollback rendering and visual markup highlighting. That is the presentation layer's own work and is not repeated here.
- A pixel-identical reproduction of any reference terminal application; comparability is behavioural and functional.
- Moving model access, sandbox execution, independent QA, review or release approval out of the engine, or making the engine depend on a presentation layer.
- Removing or changing the non-interactive command surface used by scripts.
- The cancelled machine-readable-failures work; it is not part of this milestone.
- Any new process step, gate or approval; the recorded task lifecycle and release rules stay as they are.
- Publication or deployment: those stages belong to the process, not to this work.
- Automated checks over written documentation.

## Risks

- The central risk is repeating the previous failure and shipping another console wrapper: if an answer only appears whole at the end, or actions and changes are shown only as a final summary, the requirement is not met however many other items pass.
- The engine obtains one answer per request, so incremental delivery must come from progress that is genuinely observable during that work; if the only way to show pieces is a fabricated replay, the evidence is worthless and should be rejected on reading.
- Accepting a message while an answer is in progress touches the run loop and can destabilise the established rule that a project works on one task at a time.
- Presenting a change and taking the decision inside the session can conflict with the existing way changes are applied to files, producing double application or a change applied without a decision.
- Preserving the conversation across a restart can collide with existing conversation state, producing duplicated or lost history.
- Bounded evidence can still be judged insufficient if it does not name, per behaviour, what was observed; earlier releases failed exactly on unbounded review of live session behaviour.
- The engine and the presentation layer are an installed pair; what that layer expects of the engine cannot be verified from inside this project.
- Very long answers, very many actions and very large inputs can make the session unresponsive in practice.
- The scope of this task can drift back into the presentation layer's screen and keyboard work, which belongs elsewhere and would make the change impossible to complete here.
- Stalled or repeatedly replanned releases can keep correctly delivered work from being published.

## Open Questions

- None.

## Assumptions

- The behaviour is delivered for the engine together with the already published presentation layer acting as one installed pair; that layer's own interface work is not re-opened here.
- Where the engine already provides part of the behaviour — proposing and applying changes to files, the recorded conversation, and the record of actions — only the gap is changed, and the behaviour already agreed in the project remains the baseline that must not be weakened.
- Incremental delivery is defined by what the session observes — text appearing before the answer completes — not by how the answer is obtained.
- The agent's formatting (headings, list markers, emphasis, code spans and blocks, tables, quotes) is passed through intact; rendering it belongs to the presentation layer, not the engine.
- The agreed 20/80 slice for this milestone is exactly the core loop in this specification: live dialog, input without length limits, action visibility, change decisions, preserved context and failure handling.
- Bounded evidence means one recorded observation per behaviour, produced by exercising real behaviour rather than by replaying fixed output.

## Related Documents

- PLAN.md
- CHANGELOG.md
- docs/engine-behaviour.md
- docs/engine-behaviour-audit.md
- docs/program/decisions.md
- docs/program/requests/20261130185610451844_forgel-code-interactive-agent-environment-with-claude-code-l.md

## Revision History

- 1.0.0 — initial specification for the release-audit behaviour gap: the interactive session must actually deliver incremental answers, input during work, action visibility, in-session change decisions with applied-once semantics, restart continuity and failure handling, with bounded end-to-end evidence for the delivered pair.
- 1.0.1 — grouped requirements and acceptance into seven cohesive work packages, removed implementation detail from requirements, acceptance, constraints, goals, user stories, risks, open questions and assumptions, and kept written documentation judged by reading only.
- 1.0.2 — gave every work package an explicit title and kept the package indices as integers with each index appearing exactly once.
