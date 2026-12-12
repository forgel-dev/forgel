# Task Spec: Keep the owner's accept and send-back decisions working from the client

## Document Information

| Field | Value |
|-------|-------|
| Feature | Keep the owner's accept and send-back decisions working from the client |
| Project | — |
| Task | `20261212092853_keep-the-owner-s-accept-and-send-back-de` |
| Plan | `` |
| Repository | `main` |
| Status | Specification |
| Version | 1.0.0 |
| Created | 2026-12-12T14:19:13+00:00 |
| Source | Plan `` |
| Author | Forgel requirements writer |

## Research

—

## Overview

When the owner uses Forgel Code to accept a finished task or to send a task back with a reason, the decision reaches the engine as a request the engine does not recognise as a task decision, and the session reports an unknown/unsupported request instead of a defined outcome. The owner's explicit decision is therefore lost and the task is left in an ambiguous state with no way to accept it or to return it to work with the stated reason.

**Outcome:** Accepting a finished task through the client and sending a task back with a stated reason are both recognised engine task decisions: each yields a reported, defined outcome in the session instead of an unknown-request failure, an accepted finished task is reported as complete with no new acceptance stage, and a task sent back resumes implementation with the stated reason carried and readable afterwards.

## Product Intent

The owner's explicit task decisions made from Forgel Code must always land as defined work: the client stays a thin UI over the engine's decisions (D-002, D-012), the engine never answers a legitimate owner decision with an unknown request, and review remains the last stage with no separate acceptance gate (D-120).

## User Experience

In a live Forgel Code session the owner asks to accept a finished task and sees a clear, defined confirmation that the task is complete; or asks to send a task back, types the reason, and sees the task return to work with that reason recorded and readable. Neither action produces an 'unknown request' error.

## Roadmap

—

## Goals

- The owner's explicit accept and send-back decisions made from Forgel Code always produce defined, reported outcomes.
- No legitimate owner task decision is answered with an unknown-request failure.
- A task sent back returns to work carrying the owner's stated reason, and an accepted finished task stays complete.

## Non-Goals

- Introducing an acceptance state, acceptance gate or owner sign-off stage (D-120).
- Changing how the client renders tasks, questions, progress or results.
- Implementing task decisions or commands inside the client instead of forwarding them (D-002, D-012).
- Modifying the client repository.
- Changing how releases are audited or published.

## User Decisions

| ID | Decision | Source |
|----|----------|--------|
| — | The client is a thin UI over the engine's parameterized commands; it does not call the model, read project files or run checks itself. | D-002, docs/program/decisions.md |
| — | Forgel Code is a thin UI client over the Forgel engine; the parameterized engine command line remains and the chat mode is what gets replaced. | D-012, docs/program/decisions.md |
| — | The client lives in a separate public repository (`code`); the engine changes happen in `main`. | D-013, docs/program/decisions.md |
| — | The engine's commands are entered through `/` with a suggestion list navigable by arrows and accepted with Enter, and hand-typing also works without breaking ordinary arrow and Enter behaviour. | D-049, docs/program/decisions.md |
| — | Real-terminal end-to-end verification remains mandatory and must fail on a regression. | D-051, docs/program/decisions.md |
| — | Review is the last stage: a task whose independent review passes is done; there is no separate acceptance state, owner sign-off or acceptance gate, and only an explicit controller or audit decision may resume a finished task as separate work. | D-120, FORGEL.md and AGENTS.md |

## Functional Requirements

- **FR-1**: Requesting through the client to accept a task is a supported engine task decision: the engine returns a reported outcome for it and never reports the request as unknown or unsupported.
- **FR-2**: Requesting through the client to send a task back with a stated reason is a supported engine task decision: the engine returns a reported outcome for it and never reports the request as unknown or unsupported.
- **FR-3**: Accepting a task whose work is already finished reports that the task is complete and records the owner's confirmation without introducing an acceptance stage or changing the task's finished state.
- **FR-4**: Sending back a task with a stated reason returns it to implementation, and the stated reason is carried with the task and readable afterwards as the reason for the return.

## User Stories

- As the owner, I want to accept a finished task from Forgel Code and be told plainly that it is complete, so that my decision is recorded and nothing is left ambiguous.
- As the owner, I want to send a task back with a reason from Forgel Code and see it return to work carrying that reason, so that rework starts from my stated reason.
- As the owner, I want neither decision to come back as an unknown request, so that I can trust the client to reach the engine.

## Acceptance Criteria

- **AC-1**: Asking to accept a task produces an outcome the session reports, and that outcome is never an unknown-request or unsupported-request report.
- **AC-2**: Asking to send a task back with a stated reason produces an outcome the session reports, and that outcome is never an unknown-request or unsupported-request report.
- **AC-3**: Accepting a finished task reports it complete, leaves its finished state unchanged, and introduces no acceptance stage.
- **AC-4**: Sending back a task with a stated reason returns it to implementation, and the reason is readable afterwards as the reason for the return.

## Work Packages

### 1. All requirements
- Requesting through the client to accept a task is a supported engine task decision: the engine returns a reported outcome for it and never reports the request as unknown or unsupported.
- Requesting through the client to send a task back with a stated reason is a supported engine task decision: the engine returns a reported outcome for it and never reports the request as unknown or unsupported.
- Accepting a task whose work is already finished reports that the task is complete and records the owner's confirmation without introducing an acceptance stage or changing the task's finished state.
- Sending back a task with a stated reason returns it to implementation, and the stated reason is carried with the task and readable afterwards as the reason for the return.
- Asking to accept a task produces an outcome the session reports, and that outcome is never an unknown-request or unsupported-request report.
- Asking to send a task back with a stated reason produces an outcome the session reports, and that outcome is never an unknown-request or unsupported-request report.
- Accepting a finished task reports it complete, leaves its finished state unchanged, and introduces no acceptance stage.
- Sending back a task with a stated reason returns it to implementation, and the reason is readable afterwards as the reason for the return.

## End-to-end Scope

—

## Scope Boundaries

- The engine treating an accept decision on a task as a supported task decision that returns a reported outcome.
- The engine treating a send-back decision with a stated reason as a supported task decision that returns a reported outcome.
- Defining the effect of accepting a finished task: reported as complete, state unchanged, no new acceptance stage.
- Defining the effect of sending a task back: the task returns to implementation and the stated reason is carried and readable afterwards.
- A real-terminal proof, driven through the real client against the real engine, that accept and send-back each yield a defined reported outcome and never an unknown-request report.
- Introducing an acceptance state, acceptance gate or owner sign-off stage (D-120).
- Changing how the client renders tasks, questions, progress or results.
- Implementing task decisions or commands inside the client instead of forwarding them (D-002, D-012).
- Modifying the client repository.
- Changing how releases are audited or published.

## Risks

- If the real-terminal scenario set is fixed and does not accept the two added scenario names, the regression may not be caught by the real-terminal run and the gap must be closed by the release audit's full client terminal run.
- Defining accept of a finished task could drift into reintroducing an acceptance stage, contradicting D-120; the requirement must keep the finished state unchanged.
- If the client's accept/send-back forwarding does not actually map to the engine decision surface used here, the engine fix alone would not make the owner's decision succeed, and the boundary would need reconciling within this repository's side of the contract.
- The engine's existing task-decision handling may be relied on elsewhere (console, Telegram); changing recognition must not break those surfaces.

## Open Questions

- None.

## Assumptions

- A finished task is one whose work has been reviewed and the task is done; accepting it confirms completion rather than opening a new stage, consistent with review being the last stage (D-120).
- Sending back a finished task with a reason is the owner's explicit decision to resume it as separate work, which D-120 permits.
- The client already forwards accept and send-back decisions to the engine, so the failure is on the engine's recognition and handling side, and the fix belongs in the engine repository.
- The real-terminal verification adds the two named scenarios because no existing scenario exercises accept or send-back; the environment runs the real installed client against the real engine for them.
- Separate acceptance criteria are judged by the repository test gate and the real-terminal run; where the two scenarios are named they are the added ones this task introduces.

## Related Documents

- docs/program/decisions.md
- docs/program/state.md
- FORGEL.md
- AGENTS.md

## Revision History

- 1.0.0 — initial specification: accept and send-back decisions become defined engine task decisions with a real-terminal proof.
