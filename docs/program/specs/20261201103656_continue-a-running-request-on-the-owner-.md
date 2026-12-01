# Task Spec: Continue a running request on the owner's decision and stop on request

## Document Information

| Field | Value |
|-------|-------|
| Feature | Continue a running request on the owner's decision and stop on request |
| Project | — |
| Task | `20261201103656_continue-a-running-request-on-the-owner-` |
| Plan | `20261201100841_forgel-code-interactive-agent-environmen` |
| Repository | `main` |
| Status | Specification |
| Version | 1.0.0 |
| Created | 2026-12-01T10:36:56+00:00 |
| Source | Plan `20261201100841_forgel-code-interactive-agent-environmen` |
| Author | Forgel requirements writer |

## Research

—

## Overview

The engine answers one request with a single closing answer, so while a request runs there is no way for the owner to answer the confirmation the engine holds a change behind, and no way to stop an answer that is already arriving. Because of that, a prepared change can only be confirmed by abandoning the conversation and repeating the whole request, and an answer the owner has seen enough of always runs to its end. The engine side of that round trip has to exist before any client can offer a decision or an interruption inside a session.

**Outcome:** For one running request, the engine accepts the owner's approve or send-back for the change it withheld, applies it and carries the request on inside the same request and the same context; a duplicate, out-of-turn or stale decision is refused with a reason and changes nothing. While an answer is being produced the owner can stop it, the part already produced remains in the history marked as interrupted, and the next message continues the same conversation. Messages submitted during an answer are kept and handled after it. The owner's action and its result appear in the same running account of that request's work as the rest of it, and a caller that sends no decision and no stop still receives exactly what it receives today.

## Product Intent

Forgel Code must be a genuine interactive agent environment on top of the Forgel engine, functionally comparable to Claude Code by the 20/80 principle and not a console wrapper around line-based request/response. The engine remains the execution harness that owns the model, the sandbox, the checks, review and release; the client stays thin. This task delivers the engine half that makes confirmation and interruption possible inside a live session.

## User Experience

The owner writes a request and reads the agent's answer as it is produced, scrolling and typing the next message meanwhile. When the engine holds a change back, the owner approves it or sends it back with a remark right there, and the same request carries on with that change applied or avoided. When the owner has seen enough, they stop the answer; what has already arrived stays on screen marked as interrupted and the conversation continues from the same place. Nothing typed is lost and nothing has to be repeated.

## Roadmap

—

## Goals

- Let the owner answer, inside a running request, the confirmation the engine holds a change behind, and apply that answer to the same request.
- Refuse any decision that does not fit the request's state, with a reason and without side effects.
- Let the owner stop an answer in progress and keep what already arrived, marked as interrupted.
- Continue the same conversation in the same context after a decision or a stop, without losing messages typed while an answer was being produced.
- Show the owner's action, its result and the work that follows it inside the same running account of the request's work.
- Leave the decision-free path behaving exactly as it does today.

## Non-Goals

- Producing a running request's work as an ordered account in the first place; that is a separate piece of behaviour.
- Any behaviour on the client side of the pair: the live screen, keyboard handling, input history, multiline entry, markdown rendering, diff presentation, and the decision prompt inside a session.
- Keeping and restoring the dialog across restarts on the client side.
- Moving model access, sandbox execution, independent checks, review or release control out of the engine.
- Removing or altering the fixed command surface that other programs rely on.
- Deciding when the delivered behaviour is made available to others.
- Installation, finding the engine on the machine, and minimum supported engine version checks.

## User Decisions

| ID | Decision | Source |
|----|----------|--------|
| — | Forgel Code is a thin UI over the engine: it does not call the model, read project files or run checks itself. Model access, the sandbox, independent QA, review and release approval stay in the engine. | docs/program/decisions.md D-002 (user, 2026-11-16 18:31) |
| — | The parameterized command line stays in the engine; the separate client replaces the interactive chat mode only. | docs/program/decisions.md D-003 (user, 2026-11-16 18:31) |
| — | The engine's side of the client contract is one free-text way to hand a request to the engine and one answer per call for callers that send nothing extra. | docs/program/decisions.md D-007 (user, 2026-11-16 18:34) |
| — | The console utility with one input-output stream is rejected; Forgel Code must be a full interactive agent environment like Claude Code, and it is the chat mode that gets replaced. | docs/program/decisions.md D-008 and D-012 (owner, release intake 2026-12-01) |
| — | The agent dialog must not be a single-threaded input-output loop: it shows tool calls and actions, diffs, markdown-highlighted replies, and context/history. | docs/program/decisions.md D-011 (owner, release intake 2026-12-01) |
| — | The blocked Forgel Code release is replanned into ordered, independently verifiable tasks rather than left as one oversized task. | docs/program/decisions.md D-016 (owner, repeated replanning request) |
| — | The Forgel engine may be changed where that is required to deliver the Claude Code-level environment. | docs/program/decisions.md D-017 (owner, permission to change the engine during this work) |

## Functional Requirements

- **FR-1**: Package A / requirement 1: While a request is running and holding a change back for the owner's confirmation, the engine accepts the owner's decision on that same running request; there are exactly two outcomes — approve the held-back change, or return it together with the owner's remark — and taking either one neither restarts the request nor creates a second one.
- **FR-2**: Package A / requirement 2: On approval the held-back change is applied and the same request carries on with its work; the approval and what it caused are recorded in that request's history.
- **FR-3**: Package A / requirement 3: On return the change is not applied, the owner's remark is carried into the same request, and the agent carries on inside that request instead of starting over; the return and its effect are recorded in that request's history.
- **FR-4**: Package A / requirement 4: A withheld change accepts one decision at most; a second decision for the same change, a decision when nothing is withheld, and a decision for a request that is unknown or already finished are each refused with a stated reason and change nothing about the request.
- **FR-5**: Package A / requirement 5: A refused decision never ends the running request and never leaves it waiting without an answer: afterwards the request's state and the reason for the refusal are reported.
- **FR-6**: Package B / requirement 1: While an answer is being produced, the owner can stop it; further answer content ceases within a bounded time and the session stays open.
- **FR-7**: Package B / requirement 2: The part of an answer produced before a stop remains in the session history marked as interrupted, so it is distinguishable from an answer that finished on its own.
- **FR-8**: Package B / requirement 3: After a stop the same conversation continues in the same context: the owner's next message is handled there and the stop itself is recorded in the history.
- **FR-9**: Package B / requirement 4: A stop requested when no answer is being produced has no effect other than being reported as nothing to stop, and it never affects an answer produced later.
- **FR-10**: Package B / requirement 5: A message the owner submits while an answer is still being produced is accepted rather than dropped, and is handled after the answer in progress ends — whether it ended by finishing or by being stopped — with the owner's order of submission preserved.
- **FR-11**: Package C / requirement 1: The decision taken and what it caused, the stop, and the work that follows either of them appear in the same running account of that request's work as its other work, at the point where each occurred, so a reader can see which owner action produced which result.
- **FR-12**: Package C / requirement 2: When the engine cannot honour a decision or a stop because of a failure on its own side, it reports that failure in that same account together with what happened and what the owner can do next, and the session is not terminated.
- **FR-13**: Package C / requirement 3: A caller that sends neither a decision nor a stop sees no change: its request still ends with the same closing answer as today, and it still receives that answer once per call.

## User Stories

- As the owner, I want to approve or send back a change the agent has prepared without leaving the running request, so that the work carries on in the same conversation and I do not have to repeat anything.
- As the owner, I want to stop an answer I have seen enough of and keep what already arrived, so that I can correct the direction without losing the useful part.
- As the owner, I want a message I typed while the agent was answering to be kept and handled right after, so that my reading speed does not decide whether my thought survives.
- As the owner, I want a duplicated or out-of-turn decision to be refused instead of applied twice, so that one change is neither applied twice nor skipped by accident.
- As someone whose automation drives the engine, I want a request that sends no decision and no stop to end exactly as it does today, so that my automation is not disturbed by the interactive path.

## Acceptance Criteria

- **AC-1**: Package A / acceptance 1: While a request holds a change back for confirmation, approving it applies exactly that change and the same request continues its work under the same request, judged by the repository test gate.
- **AC-2**: Package A / acceptance 2: Returning the held-back change applies nothing, carries the owner's remark into the same request, and the continued work visibly reflects that remark, judged by the repository test gate.
- **AC-3**: Package A / acceptance 3: A duplicate decision for the same change, a decision with nothing withheld, and a decision for an unknown or finished request are each refused with a stated reason while the rest of the request's recorded work stays as it was, judged by the repository test gate.
- **AC-4**: Package A / acceptance 4: After any refused decision the request is still running, or still waiting in the state it was in before, and is neither abandoned nor waiting without an explanation, judged by the repository test gate.
- **AC-5**: Package B / acceptance 1: Stopping an answer ends further answer content within a bounded time and the session is still open afterwards, judged by the repository test gate.
- **AC-6**: Package B / acceptance 2: The part of a stopped answer that arrived before the stop is present in the history, is distinguishable from an answer that finished, and a message sent afterwards continues the same conversation, judged by the repository test gate.
- **AC-7**: Package B / acceptance 3: A stop requested when nothing is being produced is reported as nothing to stop and leaves an answer produced later unaffected, judged by the repository test gate.
- **AC-8**: Package B / acceptance 4: A message submitted while an answer is being produced is handled after that answer ends, in the order the owner submitted it, with nothing lost, judged by the repository test gate.
- **AC-9**: Package C / acceptance 1: The running account of one request shows the owner's approval or return and its result, and the stop and the work that follows it, at the point where each occurred, judged by the repository test gate.
- **AC-10**: Package C / acceptance 2: An engine-side failure to honour a decision or a stop is reported in that same account with what happened and a next step, and the session is not terminated, judged by the repository test gate.
- **AC-11**: Package C / acceptance 3: A caller that sends no decision and no stop still reaches the same closing outcome as before this change, once per call, judged by the repository test gate.

## Work Packages

### 1. Deciding the change a running request withheld
- Package A / requirement 1: While a request is running and holding a change back for the owner's confirmation, the engine accepts the owner's decision on that same running request; there are exactly two outcomes — approve the held-back change, or return it together with the owner's remark — and taking either one neither restarts the request nor creates a second one.
- Package A / requirement 2: On approval the held-back change is applied and the same request carries on with its work; the approval and what it caused are recorded in that request's history.
- Package A / requirement 3: On return the change is not applied, the owner's remark is carried into the same request, and the agent carries on inside that request instead of starting over; the return and its effect are recorded in that request's history.
- Package A / requirement 4: A withheld change accepts one decision at most; a second decision for the same change, a decision when nothing is withheld, and a decision for a request that is unknown or already finished are each refused with a stated reason and change nothing about the request.
- Package A / requirement 5: A refused decision never ends the running request and never leaves it waiting without an answer: afterwards the request's state and the reason for the refusal are reported.
- Package A / acceptance 1: While a request holds a change back for confirmation, approving it applies exactly that change and the same request continues its work under the same request, judged by the repository test gate.
- Package A / acceptance 2: Returning the held-back change applies nothing, carries the owner's remark into the same request, and the continued work visibly reflects that remark, judged by the repository test gate.
- Package A / acceptance 3: A duplicate decision for the same change, a decision with nothing withheld, and a decision for an unknown or finished request are each refused with a stated reason while the rest of the request's recorded work stays as it was, judged by the repository test gate.
- Package A / acceptance 4: After any refused decision the request is still running, or still waiting in the state it was in before, and is neither abandoned nor waiting without an explanation, judged by the repository test gate.

### 2. Stopping an answer and continuing the same conversation
- Package B / requirement 1: While an answer is being produced, the owner can stop it; further answer content ceases within a bounded time and the session stays open.
- Package B / requirement 2: The part of an answer produced before a stop remains in the session history marked as interrupted, so it is distinguishable from an answer that finished on its own.
- Package B / requirement 3: After a stop the same conversation continues in the same context: the owner's next message is handled there and the stop itself is recorded in the history.
- Package B / requirement 4: A stop requested when no answer is being produced has no effect other than being reported as nothing to stop, and it never affects an answer produced later.
- Package B / requirement 5: A message the owner submits while an answer is still being produced is accepted rather than dropped, and is handled after the answer in progress ends — whether it ended by finishing or by being stopped — with the owner's order of submission preserved.
- Package B / acceptance 1: Stopping an answer ends further answer content within a bounded time and the session is still open afterwards, judged by the repository test gate.
- Package B / acceptance 2: The part of a stopped answer that arrived before the stop is present in the history, is distinguishable from an answer that finished, and a message sent afterwards continues the same conversation, judged by the repository test gate.
- Package B / acceptance 3: A stop requested when nothing is being produced is reported as nothing to stop and leaves an answer produced later unaffected, judged by the repository test gate.
- Package B / acceptance 4: A message submitted while an answer is being produced is handled after that answer ends, in the order the owner submitted it, with nothing lost, judged by the repository test gate.

### 3. Owner actions in the running account, failures, and the unchanged decision-free path
- Package C / requirement 1: The decision taken and what it caused, the stop, and the work that follows either of them appear in the same running account of that request's work as its other work, at the point where each occurred, so a reader can see which owner action produced which result.
- Package C / requirement 2: When the engine cannot honour a decision or a stop because of a failure on its own side, it reports that failure in that same account together with what happened and what the owner can do next, and the session is not terminated.
- Package C / requirement 3: A caller that sends neither a decision nor a stop sees no change: its request still ends with the same closing answer as today, and it still receives that answer once per call.
- Package C / acceptance 1: The running account of one request shows the owner's approval or return and its result, and the stop and the work that follows it, at the point where each occurred, judged by the repository test gate.
- Package C / acceptance 2: An engine-side failure to honour a decision or a stop is reported in that same account with what happened and a next step, and the session is not terminated, judged by the repository test gate.
- Package C / acceptance 3: A caller that sends no decision and no stop still reaches the same closing outcome as before this change, once per call, judged by the repository test gate.

## Scope Boundaries

- Accepting the owner's approve or send-back for a change the running request has withheld, and applying it inside that same running request.
- Refusing a decision that does not fit the request's current state, with a stated reason and no effect on the request.
- Applying at most one decision per withheld change.
- Stopping an answer that is being produced, promptly and without ending the session.
- Keeping the already produced part of a stopped answer in the history, marked as interrupted.
- Continuing the same conversation, in the same context, after a decision or a stop.
- Accepting a message submitted while an answer is still being produced and handling it after that answer ends.
- Showing the owner's decision, its result, the stop and the resumed work inside the same running account of the request's work.
- Reporting an engine-side failure to honour a decision or a stop without ending the session.
- Leaving the behaviour of a caller that sends neither a decision nor a stop exactly as it is today.
- Producing a running request's work as an ordered account in the first place; that is a separate piece of behaviour.
- Any behaviour on the client side of the pair: the live screen, keyboard handling, input history, multiline entry, markdown rendering, diff presentation, and the decision prompt inside a session.
- Keeping and restoring the dialog across restarts on the client side.
- Moving model access, sandbox execution, independent checks, review or release control out of the engine.
- Removing or altering the fixed command surface that other programs rely on.
- Deciding when the delivered behaviour is made available to others.
- Installation, finding the engine on the machine, and minimum supported engine version checks.

## Risks

- One running request now takes two kinds of input — the agent's own work and the owner's decision or stop — and if they are not ordered against each other, one change can be applied twice or the request's state can be corrupted.
- A stop may only take effect after the step already under way finishes, so the owner still waits for the whole answer and the interruption is only cosmetic.
- A change may already carry a confirmation of its own; if the owner's decision and that confirmation both answer the same change, the two answers can disagree and the change is applied or skipped against the owner's wish.
- If a caller that sends nothing also waits on the new interaction, the request automation relied on may never close, so the decision-free path regresses.
- A message submitted during an answer may be delivered out of order or attached to the wrong part of the conversation if it is not held until that answer ends.
- If the running account of a request's work does not already exist when this behaviour lands, the owner's action and its result have nowhere to be seen and the outcome cannot be checked.
- A decision that cannot be tied to a request may be attributed to the wrong one, applying a change the owner was not looking at.
- Long answers and many actions in one answer may slow the interface enough that stopping or deciding feels unresponsive.

## Open Questions

- None.

## Assumptions

- The engine already reports the work of a running request as an ordered account while it happens, so the owner's action and its result have somewhere to appear.
- Approve and send-back are the only two decisions the owner can take on a withheld change; there is no partial approval of one change.
- A held-back change can only carry the owner's remark when it is returned; an approval needs none, and an empty remark on return is accepted as it stands.
- While one change is withheld the request does not go on to withhold another, so decisions are never queued behind each other.
- A stop ends the answer, not the request: the request stays alive, and abandoning a request altogether is a separate matter outside this task.
- When a stop arrives while a change is withheld, the change is not applied and the request ends that step as interrupted, keeping what it produced; the owner's next message continues the same conversation.
- Work already finished before the stop stays reported with its result; work still under way when the stop arrives is reported as stopped rather than disappearing silently.
- The already produced part of a stopped answer is kept in full, not summarised or trimmed.
- A decision or a stop belongs to the request the owner is looking at; when it cannot be tied to one it is refused rather than guessed at.
- The person deciding is the same owner who started the work; nothing about who may decide changes in this task.

## Related Documents

- docs/engine-behaviour.md
- docs/engine-behaviour-audit.md
- PLAN.md
- docs/program/decisions.md
- docs/program/state.md
- releases/0.1.0/plan.md

## Revision History

- 1.0.0 — initial specification for the engine-side continuation task of the replanned interactive-environment release: taking the owner's decision on a withheld change and stopping an answer on the same running request.
- 1.1.0 — split into three cohesive work packages of at most four acceptance criteria each and restated without any implementation detail.
- 1.2.0 — gave every work package an explicit title.
- 1.3.0 — removed repository, release-pipeline and delivery wording from scope boundaries and constraints, restating them as product boundaries only.
