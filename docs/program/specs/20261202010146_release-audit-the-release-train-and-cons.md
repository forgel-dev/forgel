# Task Spec: Release audit: The release-train and console behaviour of the engine changed without a task tha

## Document Information

| Field | Value |
|-------|-------|
| Feature | Release audit: The release-train and console behaviour of the engine changed without a task tha |
| Project | — |
| Task | `20261202010146_release-audit-the-release-train-and-cons` |
| Plan | `` |
| Repository | `main` |
| Status | Specification |
| Version | 1.0.0 |
| Created | 2026-12-02T05:13:30+00:00 |
| Source | Plan `` |
| Author | Forgel requirements writer |

## Research

—

## Overview

The engine's release-advancement behaviour and its interactive console behaviour were changed as part of delivering the interactive agent environment, but no task specified, checked or reviewed those changes. The audit therefore faces an engine change set whose effect on how releases advance and how a console session behaves was never stated as requirements, never exercised by verification and never given an independent verdict. Without this task the same gap reappears at every audit.

**Outcome:** Every engine behaviour that alters how releases advance or how an interactive console session behaves is named by an observable requirement, is exercised by verification and receives its own pass or fail verdict from an independent review. Behaviour that contradicts a stated requirement is either corrected or reported as a blocking finding, so the change set no longer contains behaviour that nobody specified, checked or reviewed.

## Product Intent

Forgel only ships engine behaviour that has been stated and reviewed. The owner must be able to trust that how a release advances and how a console session behaves are described, verified and independently judged rather than discovered after the fact. The recorded split stands: the engine owns model access, the sandbox, independent QA, review and release control, and the non-interactive command surface stays available for scripts.

## User Experience

The owner opens an interactive console session and sees the dialog history, the answer being produced, the current work state and the input line coexist without overwriting one another, scrolls while the engine works, pastes long multiline text without loss, watches each action appear with its target, result and state, and is not thrown out of the session when the engine fails. Scripts that use the non-interactive command surface keep producing exactly the results they produced before, even while such a session is open. At audit time the reviewer can point at a stated requirement and a verdict instead of an unreviewed change.

## Roadmap

—

## Goals

- Give the changed release-advancement behaviour explicit observable requirements that verification exercises and review judges.
- Give the changed console session behaviour explicit observable requirements that verification exercises and review judges.
- Confirm the non-interactive script-facing command surface still behaves as before while a console session is open.
- Remove the audit finding that engine behaviour changed without being specified, checked and reviewed, either by correcting the behaviour or by recording a verdict against each requirement.

## Non-Goals

- Adding console or release capabilities that the change set does not already contain.
- The separate interactive client's own environment — its streaming dialog, terminal line editing, action display, diff confirmation, mark-up rendering and session persistence — which is delivered in the client repository and is not this engine task.
- Moving model access, sandbox execution, independent QA, review or release control out of the engine.
- Changing or removing the non-interactive command surface used by scripts.
- Assigning, promising, rewriting or publishing any version or release.
- Pixel parity with any reference product.
- Adding, requiring or accepting an automated check that reads a documentation file.

## User Decisions

| ID | Decision | Source |
|----|----------|--------|
| — | The client is a thin UI over the engine; model access, the sandbox, independent QA, review and release approval stay in the engine. | D-002, user 2026-11-16 |
| — | The base parameterized command line stays in the engine; only the interactive chat mode is replaced. | D-003, user 2026-11-16 |
| — | The work proceeds in order: engine command surface first, then the client repository, then removal of the replaced chat mode from the engine. | D-006, user 2026-11-16 |
| — | Forgel Code is a thin UI client over the engine harness while the parameterized engine command surface remains in place. | D-012, user |
| — | The blocked Forgel Code release must be replanned into ordered, independently verifiable tasks rather than one oversized task. | D-016, user |
| — | The engine may be changed in this release if that is required for the client environment. | D-017, user |

## Functional Requirements

- **FR-1**: R1: A release is published only after an audit has completed with a verdict for that same change set; when no audit verdict exists, publication is refused and the refusal identifies the missing audit.
- **FR-2**: R2: An audit verdict with no critical or major finding allows publication and its findings appear in the audit outcome; a verdict with a critical or major finding leaves the release unpublished and returns the change set to work.
- **FR-3**: R3: A published version is immutable — its number and content never change afterwards — and a later change receives a strictly higher version, with the first stable version starting at 1.0.0.
- **FR-4**: R4: The version of a release is derived from what the project already records about its releases and changes and is never chosen by a person or an agent; the reported release outcome states the assigned version and whether the release was published.
- **FR-5**: R5: An interactive console session presents the dialog history, the current answer, the work state and the input line as separate regions that do not overwrite one another, and the history stays scrollable while work is in progress.
- **FR-6**: R6: The console accepts multiline input and pasted blocks without truncation and without a request-length limit, and delivers the entered text to the engine unaltered.
- **FR-7**: R7: While the engine works, the console shows every action with its target, its result and its state in the order the actions occurred.
- **FR-8**: R8: When the engine is unreachable, refuses, times out, or answers with content that cannot be read, the console session stays open and states what happened and what to do next.
- **FR-9**: R9: The non-interactive command surface keeps its documented behaviour while an interactive console session is running; a script obtains the same result it obtains when no console session is open.
- **FR-10**: R10: An open interactive console session neither blocks, consumes nor alters the outcome of a script's non-interactive invocation.
- **FR-11**: R11: Every behaviour of the change set that alters how a release advances or how a console session behaves is named by a requirement of this specification; a changed behaviour with no corresponding requirement is reported as a blocking finding rather than passed.
- **FR-12**: R12: For every requirement of this specification the actual behaviour of the change set is compared and a pass or fail verdict is recorded; a contradiction is either corrected in the behaviour or reported as a blocking finding.

## User Stories

- As the owner, I want every engine behaviour that changes how releases advance to be stated, verified and independently judged, so that no release policy change ships unreviewed.
- As the owner, I want the interactive console session to keep history, answer, work state and input usable at once and to survive engine failures, so that I can work without losing context.
- As a script author, I want the non-interactive command surface to behave exactly as before while a console session is open, so that automation is not disturbed by interactive use.

## Acceptance Criteria

- **AC-1**: A1: With no audit verdict recorded for the change set, publication is refused and the refusal names the missing audit.
- **AC-2**: A2: An audit whose findings are all non-blocking yields a published release whose audit outcome lists those findings, while an audit with a blocking finding yields an unpublished release and a change set returned to work.
- **AC-3**: A3: An attempt to reuse or alter an already published version is refused, and the published version remains exactly as published.
- **AC-4**: A4: The reported release outcome states the assigned version and the publication state, and that statement matches the actual publication state and the version actually in use.
- **AC-5**: B1: During an answer the console shows history, current answer, work state and input line at the same time, and scrolling the history neither loses the input line nor overwrites the running answer.
- **AC-6**: B2: A request spanning several lines and a pasted block of several thousand characters reach the engine complete and unchanged.
- **AC-7**: B3: The actions belonging to one answer appear in chronological order, each with its target, result and state.
- **AC-8**: B4: Each of the four failure kinds — unreachable, refused, timed out, unreadable answer — leaves the session open with an explanation of what happened and a stated next step.
- **AC-9**: C1: For every documented non-interactive operation the observable result is identical whether or not a console session is open.
- **AC-10**: C2: While a console session is open, non-interactive invocations complete with their normal outcome instead of hanging indefinitely or being rejected.
- **AC-11**: D1: The review records a pass or fail verdict for each requirement of this specification against the actual behaviour of the change set.
- **AC-12**: D2: The review states that no behaviour of the change set altering release advancement or console behaviour is left without a requirement, and reports any uncovered behaviour as a blocking finding.

## Work Packages

### 1. Release advancement rules
- R1: A release is published only after an audit has completed with a verdict for that same change set; when no audit verdict exists, publication is refused and the refusal identifies the missing audit.
- R2: An audit verdict with no critical or major finding allows publication and its findings appear in the audit outcome; a verdict with a critical or major finding leaves the release unpublished and returns the change set to work.
- R3: A published version is immutable — its number and content never change afterwards — and a later change receives a strictly higher version, with the first stable version starting at 1.0.0.
- R4: The version of a release is derived from what the project already records about its releases and changes and is never chosen by a person or an agent; the reported release outcome states the assigned version and whether the release was published.
- A1: With no audit verdict recorded for the change set, publication is refused and the refusal names the missing audit.
- A2: An audit whose findings are all non-blocking yields a published release whose audit outcome lists those findings, while an audit with a blocking finding yields an unpublished release and a change set returned to work.
- A3: An attempt to reuse or alter an already published version is refused, and the published version remains exactly as published.
- A4: The reported release outcome states the assigned version and the publication state, and that statement matches the actual publication state and the version actually in use.

### 2. Interactive console session
- R5: An interactive console session presents the dialog history, the current answer, the work state and the input line as separate regions that do not overwrite one another, and the history stays scrollable while work is in progress.
- R6: The console accepts multiline input and pasted blocks without truncation and without a request-length limit, and delivers the entered text to the engine unaltered.
- R7: While the engine works, the console shows every action with its target, its result and its state in the order the actions occurred.
- R8: When the engine is unreachable, refuses, times out, or answers with content that cannot be read, the console session stays open and states what happened and what to do next.
- B1: During an answer the console shows history, current answer, work state and input line at the same time, and scrolling the history neither loses the input line nor overwrites the running answer.
- B2: A request spanning several lines and a pasted block of several thousand characters reach the engine complete and unchanged.
- B3: The actions belonging to one answer appear in chronological order, each with its target, result and state.
- B4: Each of the four failure kinds — unreachable, refused, timed out, unreadable answer — leaves the session open with an explanation of what happened and a stated next step.

### 3. Script surface compatibility and review coverage
- R9: The non-interactive command surface keeps its documented behaviour while an interactive console session is running; a script obtains the same result it obtains when no console session is open.
- R10: An open interactive console session neither blocks, consumes nor alters the outcome of a script's non-interactive invocation.
- R11: Every behaviour of the change set that alters how a release advances or how a console session behaves is named by a requirement of this specification; a changed behaviour with no corresponding requirement is reported as a blocking finding rather than passed.
- R12: For every requirement of this specification the actual behaviour of the change set is compared and a pass or fail verdict is recorded; a contradiction is either corrected in the behaviour or reported as a blocking finding.
- C1: For every documented non-interactive operation the observable result is identical whether or not a console session is open.
- C2: While a console session is open, non-interactive invocations complete with their normal outcome instead of hanging indefinitely or being rejected.
- D1: The review records a pass or fail verdict for each requirement of this specification against the actual behaviour of the change set.
- D2: The review states that no behaviour of the change set altering release advancement or console behaviour is left without a requirement, and reports any uncovered behaviour as a blocking finding.

## Scope Boundaries

- Specification and verification coverage of how releases advance: audit before publication, blocking versus non-blocking findings, immutability of a published version, and where the assigned version comes from.
- Specification and verification coverage of the engine's interactive console session: coexisting regions, scrolling while work runs, multiline and pasted input, visibility of actions with target, result and state, and session survival on engine failure.
- Compatibility of the non-interactive script-facing command surface with the changed behaviours while a console session is open.
- Correction of any behaviour in the change set that contradicts a requirement of this specification.
- Adding console or release capabilities that the change set does not already contain.
- The separate interactive client's own environment — its streaming dialog, terminal line editing, action display, diff confirmation, mark-up rendering and session persistence — which is delivered in the client repository and is not this engine task.
- Moving model access, sandbox execution, independent QA, review or release control out of the engine.
- Changing or removing the non-interactive command surface used by scripts.
- Assigning, promising, rewriting or publishing any version or release.
- Pixel parity with any reference product.
- Adding, requiring or accepting an automated check that reads a documentation file.

## Risks

- The unreviewed engine behaviour may already be part of a published engine version, so this task can only cover, verify and correct it in a later change; it cannot retroactively review what shipped.
- The running engine release may hit the same unreviewed-change finding again while this task is unresolved, adding another audit cycle.
- Console behaviour is hard to judge without observing a live session, and a review-only path has previously ended without a verdict when the reviewer ran out of inspection allowance; unresolved evidence stays a real failure mode.
- Scope drift towards building new console capabilities would duplicate client work and exceed one task.
- If the engine cannot expose the action stream the console displays, the console requirements cannot be met without interface work belonging to a different change.
- A reviewer may judge the separate interactive client instead of the engine console and return a verdict about the wrong surface.
- Treating this as documentation work would invite automated checks over documentation files, which the project rules forbid.

## Open Questions

- None.

## Assumptions

- The console in question is the engine's own interactive local session, not the separate client application.
- The change set under coverage is the engine-side portion of the work that delivered the interactive environment for the current release.
- Versions already published stay published; this task covers, verifies and corrects behaviour going forward and never unpublishes anything.
- The release policy already recorded in the project is the authority for what a completed audit, a blocking finding and version assignment mean.
- Evidence for console behaviour is a recorded session of the described scenario, bounded to that scenario.
- Where current behaviour contradicts a requirement, correcting the behaviour is inside this task; where behaviour merely lacks a stated requirement, stating and verifying it is enough.

## Related Documents

- PLAN.md
- FORGEL.md
- AGENTS.md

## Revision History

- 1.0.0 — initial specification covering the previously unspecified release-advancement and console behaviour of the engine change set.
- 1.1.0 — grouped requirements and acceptance into three cohesive work packages; removed remaining technical wording from requirements, acceptance, constraints, assumptions and risks.
- 1.2.0 — gave every work package an explicit title.
