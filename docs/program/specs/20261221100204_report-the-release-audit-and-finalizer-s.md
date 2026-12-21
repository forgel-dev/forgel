# Task Spec: Report the release audit and finalizer steps in the live activity stream again

## Document Information

| Field | Value |
|-------|-------|
| Feature | Report the release audit and finalizer steps in the live activity stream again |
| Project | — |
| Task | `20261221100204_report-the-release-audit-and-finalizer-s` |
| Plan | `` |
| Repository | `main` |
| Status | Specification |
| Version | 1.0.0 |
| Created | 2026-12-21T10:35:40+00:00 |
| Source | Plan `` |
| Author | Forgel requirements writer |

## Research

—

## Overview

During a release audit and the finalization that follows it, the runtime no longer reports its steps into the live work-event activity stream: a client that follows the stream sees nothing of what the audit and the finalizer are doing until the stage ends, and the repository's own unit suite is red on that behaviour, so the regression that removed or bypassed the reporting stays in place.

**Outcome:** While a release is audited and finalized, every step of the release audit and of the finalizer is reported into the live work-event activity stream as it happens, in the order it occurs and under the same project and release scope as the rest of the stream, so a client following the stream observes both stages in real time; the repository's own unit suite passes again on that behaviour, and the behaviour fails when the reporting is removed or deferred to the end of the stage.

## Product Intent

Forgel shows the owner the real work of the runtime and the models continuously, from request submission to release completion, without the owner asking: live progress is the actual actions of the model and the runtime at every stage plus status and stage transitions. The release audit and the release finalizer are stages of that pipeline and are not exempt: the owner and any client that follows the stream must see them work as it happens, through the same live event surface every other stage already uses.

## User Experience

An owner or a client following the live activity stream sees the release audit begin, sees each action the auditor performs — reading the change set, asking the model, splitting an oversized change set among reviewer subagents, re-verifying findings — and sees the audit conclude with its verdict and blocking findings, all while the audit is still running. Immediately afterwards the same stream shows the finalizer's steps: the decisions taken about each changed file and the replacement of internal pre-release versions with the final version, ending with the finalizer's result or its failure. Nothing about the audit or the finalizer appears only after the stage is over, and a failed or errored audit or finalization is visible in the stream as a failure rather than as silence. The events carry the same project and release attribution as the rest of the stream, so a client that scopes its view to one project sees its own audit and finalizer steps and no one else's, and a client that shows everything sees them in order exactly once.

## Roadmap

—

## Goals

- Release audit steps reach the live work-event activity stream as they happen, for a client following the stream.
- Release finalizer steps reach the same live stream as they happen, for a client following the stream.
- Both stages' terminal outcomes, including failure and error, are visible in the stream.
- The new events keep the stream's project and release attribution so existing client scoping is unaffected.
- The repository's own unit suite is green again on this behaviour and fails if the reporting regresses.

## Non-Goals

- Changing the transport, delivery mechanism or subscribable shape of the live event stream itself.
- Introducing new event kinds, fields or a new protocol version beyond what the stream already carries for other stages.
- Altering what the release audit or the release finalizer decide, the order in which they decide it, or the audit result format.
- Changing the release publication policy or the audit verdict gate.
- Adding, changing or removing declared end-to-end scenarios.
- Touching any client; clients already consume the stream and need no change.
- Automated checks that read documentation text.

## User Decisions

| ID | Decision | Source |
|----|----------|--------|
| — | D-039: The client must show current progress on the task or release in real time; today the task goes to the engine and nothing more is printed. | User decision log, D-039 |
| — | D-066: The client must show real-time progress of the release and task work as the actual actions of the model and runtime at each stage plus status and stage transition messages, continuously from request submission to release completion, without the owner asking. | User decision log, D-066 |
| — | D-070: The client must show a persistent, live-updating indicator of the current action while a request is processed so it never looks frozen. | User decision log, D-070 |
| — | D-124: A separate documented client-facing daemon surface is created from the current client–engine interaction, covering operations, results, errors, a real-time event stream (streaming), user questions and answers, request interruption and protocol versioning. | User decision log, D-124 |
| — | D-123: Automated tests that read documentation files are forbidden; documentation correctness is established by review of the text. | User decision log, D-123 |

## Functional Requirements

- **FR-1**: While a release audit is running, each step the audit performs is reported into the live work-event activity stream at the moment it happens and in the order it happens, without waiting for the audit to complete.
- **FR-2**: The reported audit steps cover the audit's significant activity: the start of the audit, the change set being examined, the auditor's model interaction, the splitting of an oversized change set among reviewer subagents together with the re-verification of their findings, and the audit's conclusion with its verdict and its blocking findings.
- **FR-3**: The audit's conclusion is reported with the distinction between a passed audit, a failed audit and an audit that ended in an error, so a failure or error is visible in the stream rather than ending it silently.
- **FR-4**: A client that follows the stream observes the audit steps while the audit is still in progress, not only after it has finished.
- **FR-5**: While the release finalizer is running, each step the finalizer performs is reported into the same live work-event activity stream at the moment it happens and in the order it happens, without waiting for the finalization to complete.
- **FR-6**: The reported finalizer steps cover its significant activity: the decisions taken about the changed files it inspects and the replacement of the internal pre-release versions with the final version, together with the finalizer's result.
- **FR-7**: A finalizer step that ends without a change and a finalizer that fails or ends in an error are both visible in the stream rather than being reported as silence or as success.
- **FR-8**: Audit and finalizer activity appears in the stream under the same project and release attribution as the stream's other work events, so the events reach scoped and unscoped followers alike, once each and in order.
- **FR-9**: Everything the stream reported before this change about the runtime's other stages continues to be reported unchanged, with no event lost, duplicated or reordered.
- **FR-10**: The repository's own unit suite passes again on this behaviour, and the behaviour fails when the audit and finalizer reporting is removed or delayed until the end of the stage.

## User Stories

- As the owner following the live activity stream, I want to see the release audit and the finalizer work step by step as they happen, so that the end of a release is never a silent black box.
- As a client that scopes the live stream to one project, I want the audit and finalizer steps of my release to arrive under that project like every other work event, so that my view stays complete and does not mix in other projects.
- As a maintainer, I want the repository's own unit suite to fail if these two stages stop reporting into the stream, so that the silence cannot come back unnoticed.

## Acceptance Criteria

- **AC-1**: With an audit running, a follower of the live stream receives the audit's steps as they occur, before the audit's verdict is produced; judged by the repository's own unit suite.
- **AC-2**: When the audit concludes, the stream shows the verdict, and an audit that fails or errors is shown as a failure in the stream; judged by the repository's own unit suite.
- **AC-3**: With the finalizer running, a follower of the live stream receives the finalizer's steps as they occur, covering the decisions about changed files and the final version decision; judged by the repository's own unit suite.
- **AC-4**: A finalizer that fails or errors is shown as a failure in the stream; judged by the repository's own unit suite.
- **AC-5**: Audit and finalizer activity carries the same project and release attribution as the other work events, so a scoped follower sees its own steps and an unscoped follower sees them once and in order; judged by the repository's own unit suite.
- **AC-6**: The stream still reports the runtime's other stages exactly as before; judged by the repository's own unit suite.
- **AC-7**: The repository's unit suite passes, including the observation that release audit and finalizer steps appear in the live stream while they run and that the behaviour fails when that reporting is removed or deferred to the end; judged by the repository's own unit suite.

## Work Packages

### 1. Report release audit steps in the live activity stream
- While a release audit is running, each step the audit performs is reported into the live work-event activity stream at the moment it happens and in the order it happens, without waiting for the audit to complete.
- The reported audit steps cover the audit's significant activity: the start of the audit, the change set being examined, the auditor's model interaction, the splitting of an oversized change set among reviewer subagents together with the re-verification of their findings, and the audit's conclusion with its verdict and its blocking findings.
- The audit's conclusion is reported with the distinction between a passed audit, a failed audit and an audit that ended in an error, so a failure or error is visible in the stream rather than ending it silently.
- A client that follows the stream observes the audit steps while the audit is still in progress, not only after it has finished.
- With an audit running, a follower of the live stream receives the audit's steps as they occur, before the audit's verdict is produced; judged by the repository's own unit suite.
- When the audit concludes, the stream shows the verdict, and an audit that fails or errors is shown as a failure in the stream; judged by the repository's own unit suite.

### 2. Report finalizer steps in the live activity stream
- While the release finalizer is running, each step the finalizer performs is reported into the same live work-event activity stream at the moment it happens and in the order it happens, without waiting for the finalization to complete.
- The reported finalizer steps cover its significant activity: the decisions taken about the changed files it inspects and the replacement of the internal pre-release versions with the final version, together with the finalizer's result.
- A finalizer step that ends without a change and a finalizer that fails or ends in an error are both visible in the stream rather than being reported as silence or as success.
- With the finalizer running, a follower of the live stream receives the finalizer's steps as they occur, covering the decisions about changed files and the final version decision; judged by the repository's own unit suite.
- A finalizer that fails or errors is shown as a failure in the stream; judged by the repository's own unit suite.

### 3. Keep stream attribution and preserved reporting, and restore the passing unit suite
- Audit and finalizer activity appears in the stream under the same project and release attribution as the stream's other work events, so the events reach scoped and unscoped followers alike, once each and in order.
- Everything the stream reported before this change about the runtime's other stages continues to be reported unchanged, with no event lost, duplicated or reordered.
- The repository's own unit suite passes again on this behaviour, and the behaviour fails when the audit and finalizer reporting is removed or delayed until the end of the stage.
- Audit and finalizer activity carries the same project and release attribution as the other work events, so a scoped follower sees its own steps and an unscoped follower sees them once and in order; judged by the repository's own unit suite.
- The stream still reports the runtime's other stages exactly as before; judged by the repository's own unit suite.
- The repository's unit suite passes, including the observation that release audit and finalizer steps appear in the live stream while they run and that the behaviour fails when that reporting is removed or deferred to the end; judged by the repository's own unit suite.

## End-to-end Scope

—

## Scope Boundaries

- Reporting the release audit's steps into the live work-event activity stream as they happen.
- Reporting the release finalizer's steps into the same live stream as they happen.
- Reporting the terminal outcome of both stages — success, failure or error — in the stream.
- Attributing the new events to the same project and release scope as the rest of the stream so existing client filtering keeps working.
- Restoring the passing state of the repository's own unit suite for this behaviour, with the behaviour failing on regression.
- Changing the transport, delivery mechanism or subscribable shape of the live event stream itself.
- Introducing new event kinds, fields or a new protocol version beyond what the stream already carries for other stages.
- Altering what the release audit or the release finalizer decide, the order in which they decide it, or the audit result format.
- Changing the release publication policy or the audit verdict gate.
- Adding, changing or removing declared end-to-end scenarios.
- Touching any client; clients already consume the stream and need no change.
- Automated checks that read documentation text.

## Risks

- The reporting could be restored by emitting only a start and an end event per stage, which would satisfy a shallow observation but would not deliver the real-time per-step visibility the owner requires.
- Audit steps performed inside reviewer subagents can be lost at the subagent boundary, leaving the stream silent for the longest part of an audit.
- Emitting events for both stages could double-report or reorder events that other stages already produce, and the proof must catch that rather than only checking presence.
- Proof written against a scripted model run can pass while the live path still fails to attribute events to a project or a release; the proof must assert attribution, not only arrival.
- Reporting per step raises the risk of a step failing to report when the stage raises, so the failure and error paths of both stages need their own observation.
- The stream is part of a documented client-facing surface in flight; any change to its shape here would conflict with that work and force rework.

## Open Questions

- None.

## Assumptions

- A live work-event activity stream already exists in the engine and already carries events for the runtime's other stages, including release and task transitions; this change restores reporting for two stages that stopped producing it.
- The audit and finalizer already have the places where their steps happen; the change reports those steps through the existing stream surface rather than introducing a new reporting mechanism.
- The stream's existing attribution of events to a project and a release is sufficient for audit and finalizer events; no new scoping field is needed.
- The behaviour can be observed without a live model service, so the repository's own unit suite needs no external model access to prove it.
- This task adds no end-to-end scenario because the required proof is the repository's own unit suite on the stream behaviour; the declared end-to-end set is run once by the release audit as usual.
- Reporting one event per audit and finalizer step does not require throttling or batching.

## Related Documents

- docs/program/decisions.md
- docs/program/state.md
- docs/engine-behaviour.md

## Revision History

- 1.0.0 — initial specification for the task that restores release audit and finalizer reporting into the live work-event activity stream.
- 1.1.0 — split acceptance into cohesive work packages of at most four criteria each and removed implementation detail from requirements, acceptance, constraints, goals, user stories, risks and assumptions.
- 1.2.0 — titled every work package so the grouping is valid.
