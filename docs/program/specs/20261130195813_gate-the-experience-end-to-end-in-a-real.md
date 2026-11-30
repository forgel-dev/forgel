# Task Spec: Gate the experience end to end in a real terminal

## Document Information

| Field | Value |
|-------|-------|
| Feature | Gate the experience end to end in a real terminal |
| Project | — |
| Task | `20261130195813_gate-the-experience-end-to-end-in-a-real` |
| Plan | `20261130194202_forgel-code-interactive-agent-environmen` |
| Repository | `main` |
| Status | Specification |
| Version | 1.0.0 |
| Created | 2026-11-30T19:58:13+00:00 |
| Source | Plan `20261130194202_forgel-code-interactive-agent-environmen` |
| Author | Forgel requirements writer |

## Research

—

## Overview

The milestone's acceptance is the experience an owner sees in a live terminal, yet the existing end-to-end verification only drives one-shot non-interactive invocations and inspects captured text. A client that regressed back to a single-threaded ask-answer console, that truncated a long message, that showed nothing until the answer was complete, that hid tool calls, that applied file changes without a visible difference or a decision inside the interface, that printed raw markup, or that lost the dialogue on restart would still satisfy the existing verification. Nothing proves the experience from a real terminal.

**Outcome:** An offline end-to-end acceptance session starts the real engine against a fixed script in place of a live model, attaches the interactive client to a real terminal, drives one realistic session there, and ends in failure naming the missing experience unless the terminal shows all of: a multi-line message of several thousand characters submitted as one unchanged request; an answer that becomes visible before it ends and can be interrupted while keeping its shown part; the owner's next message accepted while an answer is still being produced; a tool call displayed with its target and its result in order; a file change displayed as a difference with distinguishable added and removed content and decided inside the interface; markdown and code displayed as marked-up text; and, after a restart, the earlier dialogue visible and continued in the same context. The verification is deterministic, needs no network, no provider credentials and no human decision, and proves its own checks can fail.

## Product Intent

Forgel Code must be a real interactive agent environment over the Forgel engine, comparable to the reference agent environment by the owner's 20/80 reading — the requirement every previous iteration failed by shipping a linear ask-answer console. The engine stays as released; only the client is rebuilt. This task supplies the milestone's acceptance instrument: the experience itself, observed in a terminal, rather than a captured stream.

## User Experience

The owner runs the project's end-to-end acceptance session and receives a verdict about the product, not about a log: when the client behaves like an interactive agent environment the verdict is positive, and when any part of that experience is missing the verdict is negative and names the exact experience that was absent together with what the terminal last showed. The owner never has to watch a live session by hand to know whether the acceptance holds, and is never told the experience passed on the strength of non-interactive captured text alone.

## Roadmap

—

## Goals

- The acceptance is provable from what a terminal shows, not from captured non-interactive text.
- A client that regressed to a single-threaded ask-answer console, truncated a long message, hid tool calls, applied a change without a visible difference or a decision inside the interface, printed raw markup, or lost the dialogue on restart makes the verdict negative.
- A negative verdict names the missing experience and shows what the terminal last displayed, so the failure is actionable without watching a session by hand.
- The verification proves its own checks can fail by returning a negative verdict for a control session.
- The verification stays offline, deterministic and free of human decisions, and leaves every existing check in place.

## Non-Goals

- Rebuilding or changing the interactive surface of the client; this task judges that surface and does not build it
- Changing the engine's behaviour, its command surface or its version
- Comparing against the reference agent environment at runtime, obtaining its source, or reproducing its screen pixel for pixel
- Replacing or loosening the project's existing checks
- Adding any automated check that reads a documentation file
- Covering staging, production, deployment, cost accounting or the engine's release process in this verification
- Exercising a real model provider, real credentials or the network

## User Decisions

| ID | Decision | Source |
|----|----------|--------|
| — | The client is a thin UI over the engine's parameterized commands; it does not call the model, read project files or run checks itself. Model access, the sandbox, independent QA, review and release approval stay in the engine. | docs/program/decisions.md D-002 (user, 2026-11-16 18:31) |
| — | The base parameterized command line stays in the engine; the separate client replaces the interactive chat mode. | docs/program/decisions.md D-003 (user, 2026-11-16 18:31) |
| — | The work happens in order: engine commands first, then the client and the console move, then removal of the replaced chat mode from the engine. | docs/program/decisions.md D-006 (user accepted the proposal, 2026-11-16 18:34) |
| — | The single free-text engine entry point is the engine's own free-text command, and the active project is an engine-side session with the default key local. | docs/program/decisions.md D-007 (user accepted the proposal, 2026-11-16 18:34) |

## Functional Requirements

- **FR-1**: The verification runs one complete session with no network access, no provider credentials and no human decision, and produces the same verdict on repeated runs of the same change set.
- **FR-2**: The verification drives the engine with a fixed script in place of a live model, so the answers, the actions and the file change the session contains are fixed in advance and do not vary between runs.
- **FR-3**: The verification exercises the available interactive client attached to a real terminal, and never treats a non-interactive call of the client or its captured text as evidence of the experience.
- **FR-4**: The verification reports success only when every expected experience was observed in the terminal, and otherwise reports failure naming the missing experience and showing what the terminal last displayed at that point.
- **FR-5**: The verification contains at least one control session that deliberately omits an expected experience, and the verdict for it is negative, proving that its checks can actually fail.
- **FR-6**: A message of several thousand characters containing line breaks is accepted by the input surface, is not truncated, is not split, and reaches the engine as one unchanged request.
- **FR-7**: The answer is visible in the terminal while it is still being produced: what the terminal shows at an intermediate moment is an initial part of the answer that ends up complete, not an empty screen followed by the whole answer.
- **FR-8**: While an answer is being produced the owner can compose and submit the next message without waiting, and the session accepts it and continues in the same dialogue.
- **FR-9**: An answer being produced can be interrupted from the session, the part already shown stays in the dialogue, and the session accepts a further message afterwards.
- **FR-10**: Every action the engine reports during an answer is displayed in the session in the order it happened, together with its target and its result.
- **FR-11**: A file change is displayed as a difference in which added and removed content are distinguishable from each other and from unchanged context.
- **FR-12**: A file change is decided by the owner inside the session before it is applied — confirming applies it, rejecting leaves the file exactly as it was — and the session stays usable afterwards in both cases without ending the input flow.
- **FR-13**: An answer containing a heading, a list, emphasis, inline code, a fenced code block, a table and a quote is displayed so each construct is distinguishable from plain characters, and is not displayed as its raw markup text.
- **FR-14**: The dialogue is saved, so after the client is restarted the earlier exchanges are visible when scrolled back and a new message sent afterwards continues the same conversation and context rather than starting an empty one.
- **FR-15**: When the engine refuses or cannot serve a request, the terminal session stays open and shows what happened and what to do next instead of ending the input flow.
- **FR-16**: What the verification leaves behind is sufficient for a reader to judge the whole experience as an interactive agent environment with a live, non-serial dialogue rather than a console wrapper with one ask-answer flow.

## User Stories

- As the owner of Forgel Code I want the project's end-to-end acceptance session to run one real session in a real terminal against a fixed script in place of a live model, so that acceptance is decided by the experience I will actually have and not by captured text.
- As the owner I want a negative verdict to tell me exactly which part of the experience was missing and what the terminal last showed, so that a failed acceptance becomes a concrete piece of work rather than a log I must interpret.
- As the owner I want this verification to run offline with no credentials and no decisions from me, so that acceptance never depends on access or on my availability.
- As a reviewer I want a control session that lacks an experience to produce a negative verdict, so that I can trust that a positive verdict means something.

## Acceptance Criteria

- **AC-1**: The offline end-to-end acceptance session, under the project's normal verification, ends with a positive verdict with no network access, no provider credentials and no human answer.
- **AC-2**: Two consecutive runs of the verification on the same change set produce the same verdict.
- **AC-3**: For the control session that omits an expected experience the verdict is negative and its reported reason names that experience.
- **AC-4**: What a negative run leaves behind shows what the terminal last displayed for the step that failed, not merely captured text of non-interactive calls.
- **AC-5**: In the session a message of several thousand characters with line breaks reaches the engine as one request whose content equals what was composed, with no truncation and no split.
- **AC-6**: Part of the answer's text is observed in the terminal before the answer ends, and that earlier text is an initial part of the final answer.
- **AC-7**: With an answer still being produced, the next message is accepted and answered in the same dialogue.
- **AC-8**: An interrupted answer leaves its already-shown part in the dialogue and the session accepts a further message afterwards.
- **AC-9**: The session displays the scripted tool call with its target and its result, in the order the engine reported them.
- **AC-10**: The file change appears as a difference in which the added line and the removed line are each distinguishable and the unchanged context is distinguishable from both.
- **AC-11**: A change confirmed inside the session is applied, and a change rejected inside the session leaves the file unchanged, with the session still usable in both cases.
- **AC-12**: The scripted answer's heading, list, inline code, code block, table and quote each appear as marked-up text, and the raw markup characters of that answer do not appear as its displayed text.
- **AC-13**: After the client is restarted inside the verification, the earlier exchange is visible when the dialogue is scrolled back and the next message is answered within the same conversation.
- **AC-14**: The failing-request exchange shows the session still open with a statement of what happened and what to do next, judged from the recorded terminal content of that step.
- **AC-15**: A reader of the recorded terminal content of the full session judges it an interactive agent environment with a live, non-serial dialogue, not a console wrapper with one ask-answer flow and not a transcript of non-interactive calls.

## Work Packages

### 1. Verification environment and judgement
- The verification runs one complete session with no network access, no provider credentials and no human decision, and produces the same verdict on repeated runs of the same change set.
- The verification drives the engine with a fixed script in place of a live model, so the answers, the actions and the file change the session contains are fixed in advance and do not vary between runs.
- The verification exercises the available interactive client attached to a real terminal, and never treats a non-interactive call of the client or its captured text as evidence of the experience.
- The verification reports success only when every expected experience was observed in the terminal, and otherwise reports failure naming the missing experience and showing what the terminal last displayed at that point.
- The verification contains at least one control session that deliberately omits an expected experience, and the verdict for it is negative, proving that its checks can actually fail.
- The offline end-to-end acceptance session, under the project's normal verification, ends with a positive verdict with no network access, no provider credentials and no human answer.
- Two consecutive runs of the verification on the same change set produce the same verdict.
- For the control session that omits an expected experience the verdict is negative and its reported reason names that experience.
- What a negative run leaves behind shows what the terminal last displayed for the step that failed, not merely captured text of non-interactive calls.

### 2. Live dialogue and input
- A message of several thousand characters containing line breaks is accepted by the input surface, is not truncated, is not split, and reaches the engine as one unchanged request.
- The answer is visible in the terminal while it is still being produced: what the terminal shows at an intermediate moment is an initial part of the answer that ends up complete, not an empty screen followed by the whole answer.
- While an answer is being produced the owner can compose and submit the next message without waiting, and the session accepts it and continues in the same dialogue.
- An answer being produced can be interrupted from the session, the part already shown stays in the dialogue, and the session accepts a further message afterwards.
- In the session a message of several thousand characters with line breaks reaches the engine as one request whose content equals what was composed, with no truncation and no split.
- Part of the answer's text is observed in the terminal before the answer ends, and that earlier text is an initial part of the final answer.
- With an answer still being produced, the next message is accepted and answered in the same dialogue.
- An interrupted answer leaves its already-shown part in the dialogue and the session accepts a further message afterwards.

### 3. Actions, differences and confirmation
- Every action the engine reports during an answer is displayed in the session in the order it happened, together with its target and its result.
- A file change is displayed as a difference in which added and removed content are distinguishable from each other and from unchanged context.
- A file change is decided by the owner inside the session before it is applied — confirming applies it, rejecting leaves the file exactly as it was — and the session stays usable afterwards in both cases without ending the input flow.
- The session displays the scripted tool call with its target and its result, in the order the engine reported them.
- The file change appears as a difference in which the added line and the removed line are each distinguishable and the unchanged context is distinguishable from both.
- A change confirmed inside the session is applied, and a change rejected inside the session leaves the file unchanged, with the session still usable in both cases.

### 4. Rich rendering and session continuity
- An answer containing a heading, a list, emphasis, inline code, a fenced code block, a table and a quote is displayed so each construct is distinguishable from plain characters, and is not displayed as its raw markup text.
- The dialogue is saved, so after the client is restarted the earlier exchanges are visible when scrolled back and a new message sent afterwards continues the same conversation and context rather than starting an empty one.
- The scripted answer's heading, list, inline code, code block, table and quote each appear as marked-up text, and the raw markup characters of that answer do not appear as its displayed text.
- After the client is restarted inside the verification, the earlier exchange is visible when the dialogue is scrolled back and the next message is answered within the same conversation.

### 5. Failure resilience and whole-session judgement
- When the engine refuses or cannot serve a request, the terminal session stays open and shows what happened and what to do next instead of ending the input flow.
- What the verification leaves behind is sufficient for a reader to judge the whole experience as an interactive agent environment with a live, non-serial dialogue rather than a console wrapper with one ask-answer flow.
- The failing-request exchange shows the session still open with a statement of what happened and what to do next, judged from the recorded terminal content of that step.
- A reader of the recorded terminal content of the full session judges it an interactive agent environment with a live, non-serial dialogue, not a console wrapper with one ask-answer flow and not a transcript of non-interactive calls.

## Scope Boundaries

- An offline end-to-end acceptance session that drives the engine and the interactive client together in one real terminal session
- A fixed script in place of a live model, so the session is deterministic without network access or provider credentials
- Experience checks in the terminal: multi-line unlimited input, an answer visible before it ends, interruption, composing while an answer is in progress
- Experience checks in the terminal: a tool call with its target and result in order, a file change shown as a difference, a decision made inside the interface for both confirming and rejecting
- Experience checks in the terminal: rendered markdown and code, and a restarted session that shows and continues the earlier dialogue
- Failure reporting that names the missing experience and shows what the terminal last displayed
- A control session that deliberately lacks an experience and must make the verdict negative
- Keeping the verification offline, deterministic and free of human decisions, and leaving every existing check in place
- Rebuilding or changing the interactive surface of the client; this task judges that surface and does not build it
- Changing the engine's behaviour, its command surface or its version
- Comparing against the reference agent environment at runtime, obtaining its source, or reproducing its screen pixel for pixel
- Replacing or loosening the project's existing checks
- Adding any automated check that reads a documentation file
- Covering staging, production, deployment, cost accounting or the engine's release process in this verification
- Exercising a real model provider, real credentials or the network

## Risks

- The interactive surface of the client is being built separately in the same milestone; until that work lands the verification is negative on the experiences it cannot observe. That is the intended outcome, but a reader may mistake a correctly negative verdict for a broken check.
- Terminal-based judgement is sensitive to terminal size, wrapping and timing: comparing raw screen bytes can fail on differences that are not experience regressions, while too coarse a comparison can pass a session that lacks an experience.
- The fixed script may be too narrow: a scenario that is short and tidy can pass while the real client still degrades on longer answers or on many actions within one answer.
- The reference agent environment the owner names as the behavioural benchmark has no documented capability list beyond the behaviours the owner enumerated (multi-line input with history, one non-serial live surface, visible tool calls and actions, inline differences confirmed in the interface, rendered markdown and code, persisted session context). Its further surfaces, such as its permissions model and remote services, are undocumented; this specification therefore neither requires nor simulates them, and acceptance rests only on the enumerated behaviours observed in the client's own session against the engine's progress reports.
- A control session can be written so loosely that it fails for an unrelated reason, which would make the argument that the checks are not vacuous worthless.
- The shape of the progress the engine reports to a caller that follows the work may still evolve, so a verification bound to one ordering could fail on a legitimate improvement.
- Restarting the client inside the verification can leave a terminal session or background activity behind, which would make later runs flaky rather than failing honestly.

## Open Questions

- The reference agent environment named as the behavioural benchmark has no documented capability list beyond the behaviours the owner enumerated; research may later describe its further surfaces, but this task's acceptance depends on none of them and no comparison against it is performed.

## Assumptions

- The interactive client is already startable together with the engine; the requirements state only what this task guarantees.
- The engine can already accept a request that asks to follow the work and report progress, tool calls and a pending file change while it works; the verification consumes that behaviour without asking for new engine behaviour.
- A refusal or an unavailable engine is part of the fixed script, so the requirement that the session stays open is exercised without breaking the engine.
- The decision inside the interface is the engine's existing decision point surfaced in the session, not a second approval invented by the client.
- Similarity to the reference agent environment means the behaviours the owner enumerated, not a pixel-identical reproduction of another product's screen.
- The saved dialogue needed for the restart step belongs to the client, so a restarted client can show and continue it without the engine replaying the conversation.
- The verification finishes quickly enough to be part of the project's normal verification and reports its failure reason instead of captured text.

## Related Documents

- docs/program/decisions.md
- docs/program/state.md
- docs/program/requests/20261130185610451844_forgel-code-interactive-agent-environment-with-claude-code-l.md
- PLAN.md

## Revision History

- 1.0.0 — 2026-11-30 — Initial request recorded.
- 1.1.0 — 2026-12-01 — Respec after the planner blocked the task: the reference agent environment is no longer declared a blocking external dependency. It is recorded only as the owner's named behavioural benchmark whose further capabilities are undocumented, and the task requires no access to it, no comparison against it and no artifact from it. Every requirement and acceptance criterion rests on behaviour observable in the client's own session against the engine's progress reports.
- 1.2.0 — 2026-12-01 — Requirements and acceptance criteria grouped into cohesive work packages of at most four acceptance criteria each, with every index appearing exactly once.
- 1.3.0 — 2026-12-01 — Every work package carries a title.
- 1.4.0 — 2026-12-01 — Work package acceptance indices brought back inside range and every index still appears in exactly one package.
- 1.5.0 — 2026-12-01 — Remaining implementation detail removed from problem, scope, non-goals, constraints, goals and assumptions: no reference to another codebase, project location or holding, no command, file, path, identifier, provider or tool name, environment variable or runtime step remains, and no automated check that reads a documentation file is required or accepted.
