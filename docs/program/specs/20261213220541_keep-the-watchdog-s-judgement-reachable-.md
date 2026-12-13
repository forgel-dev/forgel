# Task Spec: Keep the watchdog's judgement reachable and compare each progress run on its own record

## Document Information

| Field | Value |
|-------|-------|
| Feature | Keep the watchdog's judgement reachable and compare each progress run on its own record |
| Project | — |
| Task | `20261213220541_keep-the-watchdog-s-judgement-reachable-` |
| Plan | `20261213103833_size-a-large-product-request-by-volume-i` |
| Repository | `main` |
| Status | Specification |
| Version | 1.0.0 |
| Created | 2026-12-13T22:05:41+00:00 |
| Source | Plan `20261213103833_size-a-large-product-request-by-volume-i` |
| Author | Forgel requirements writer |

## Research

—

## Overview

Two defects in the engine's own behaviour: the judgement of a watched command could be delayed or lost when evidence collection is slow or has produced no sample yet, so a long-running command could go unjudged; and the comparison of two independent runs of the same work inside one project compared a history that already contained the first run's turns, so reader independence could not be verified without a false duplicate.

**Outcome:** A watched command that outlives the observed threshold is judged even when the first process sample is slow or absent — with the watched process itself standing in as evidence — the watch stays in force until after the verdict is produced, the verdict is recorded, and evidence collection is bounded so it cannot postpone the judgement past its next scheduled check. The comparison of two independent runs of the same work inside one project compares only what each run itself produced, with each run given its own share of the project's conversation stream, so a false duplicate no longer appears, and every assertion the comparison already carried still holds. The engine's own tests pass as a whole, including those of the watch judgement and of the progress comparison, and every engine source compiles without error.

## Product Intent

Forgel's daemon acts autonomously on long-running calls, and it may only do so while it can judge them: a judgement that cannot be reached or is silently skipped stops work that should have continued, and a verdict nobody recorded is a decision the owner cannot inspect. Separately, the engine must be able to prove that two independent runs of the same work are in fact independent, because that proof is how reader independence is trusted. Both are correctness underpinnings of the autonomous studio rather than user-facing features.

## User Experience

The owner does not experience these changes as a new surface. In practice a long call on a busy machine is still judged, the verdict still appears where the run's verdicts are recorded, and the owner is not left with work that quietly stopped because evidence could not be collected in time; and verification of independent runs keeps passing without mistaking the earlier run's turns for something the later run produced.

## Roadmap

—

## Goals

- A watched command that outlives the observed threshold is judged even on a loaded host, so autonomous work is never left without a verdict.
- When no sample has landed, the watched process itself is enough to judge, so the judgement is produced rather than postponed.
- The verdict of such a command is recorded, and the watch never lapses while the judgement is produced.
- Evidence collection cannot postpone a judgement past its next scheduled check.
- The independence of two runs of the same work is verified on what each run itself produced, without a false duplicate.
- Every assertion the progress comparison already carried survives, and the engine's whole test collection and compilation stay clean.
- The mid-cycle owner message behaves exactly as it did before.

## Non-Goals

- Changing any behaviour of the mid-cycle owner message
- Changing the reasoning, role or prompt of the liveness judgement itself
- Changing the recorded rule that a command which cannot be judged stops after consecutive checks without a verdict
- Changing the recorded rule about how long a watch survives
- Adding, removing or weakening assertions of the progress comparison
- Adding or changing any end-to-end surface, scenario or user-facing behaviour
- Changing release versions or publication policy

## User Decisions

| ID | Decision | Source |
|----|----------|--------|
| — | A command the liveness judgement cannot judge stops after consecutive checks without a verdict, and every verdict on a command is recorded. | FORGEL.md, recorded user decision log, decision D-124 |
| — | A watched long call keeps its watch renewed before the judgement is asked for, so the watch never depends on the model answering. | FORGEL.md, recorded user decision log, decision D-127 |
| — | Unit tests belong to the engine's own gate; the environment contract carries build, setup and end-to-end gates only. | FORGEL.md, recorded user decision log, decision D-125 |
| — | Every product file left undecided at completion receives one decision instead of being silently kept or silently attributed. | FORGEL.md, recorded user decision log, decision D-105 |
| — | Work never takes in unrelated changes; only the change set that belongs to the behaviour is part of it. | FORGEL.md, recorded user decision log, decision D-097 |

## Functional Requirements

- **FR-1**: A watched command that outlives the observed threshold receives a verdict, including when no process sample has completed by the time the judgement is due.
- **FR-2**: When the judgement is due and no process sample has landed, the evidence used is the watched process itself, so the verdict is produced rather than deferred.
- **FR-3**: The watch on the running command stays in force until after the verdict is produced, so the judgement is never made against a lapsed watch.
- **FR-4**: The verdict of a watched command is recorded where the run's verdicts are recorded, whether or not a process sample arrived first.
- **FR-5**: Collecting evidence for one judgement finishes within the interval of a single check cycle, so a slow or unresponsive collection cannot postpone that judgement past its next scheduled check.
- **FR-6**: Comparing two independent runs of the same work inside one project compares what each run itself produced and nothing else.
- **FR-7**: Each run in that comparison sees only its own share of the project's conversation stream, so turns produced by the other run never appear as that run's output.
- **FR-8**: The comparison reports neither a duplicate nor a missing turn caused by one run seeing the other run's turns, so reader independence is verified on its own evidence.
- **FR-9**: Every assertion the comparison already carried remains in force and continues to hold.
- **FR-10**: The engine's whole test collection passes, including those of the watch judgement and of the progress comparison, and every engine source is free of compilation errors.
- **FR-11**: The behaviour of the mid-cycle owner message is unchanged by this work.

## User Stories

- As the owner of autonomous work, I want a watched command that runs long to be judged even on a busy machine, so that the work is not left without a verdict.
- As the owner, I want the verdict of a watched command recorded, so that I can see what was decided and on what evidence.
- As the owner, I want the independence of two runs of the same work to be verified on what each run produced, so that the verification means what it claims.
- As the owner, I want the engine's own checks to stay clean afterwards, so that these fixes did not displace something else.

## Acceptance Criteria

- **AC-1**: A watched command that outlives the observed threshold is judged while the first process sample is still outstanding; judged by the engine's own tests.
- **AC-2**: With no process sample available at the moment of judgement, a verdict is produced from the watched process itself; judged by the engine's own tests.
- **AC-3**: The watch stays in force up to the moment of judgement and that verdict appears where the run's verdicts are recorded; judged by the engine's own tests.
- **AC-4**: Evidence collection for one judgement finishes inside a single check cycle and the judgement still takes place at its next scheduled check; judged by the engine's own tests.
- **AC-5**: Two independent runs of the same work inside one project are compared on what each run produced, and neither a duplicate nor a missing turn is reported for either run; judged by the engine's own tests.
- **AC-6**: Every assertion the progress comparison already carried is still present and holding after the change; judged by the engine's own tests and by reading the change as a whole.
- **AC-7**: The engine's whole test collection passes and every engine source is free of compilation errors; judged by the engine's own tests and by the absence of compilation errors.
- **AC-8**: The mid-cycle owner message behaves exactly as it did before this work; judged by reading the change as a whole and by the tests that cover that message.

## Work Packages

### 1. Reachable and recorded judgement of a long-running watched command
- A watched command that outlives the observed threshold receives a verdict, including when no process sample has completed by the time the judgement is due.
- When the judgement is due and no process sample has landed, the evidence used is the watched process itself, so the verdict is produced rather than deferred.
- The watch on the running command stays in force until after the verdict is produced, so the judgement is never made against a lapsed watch.
- The verdict of a watched command is recorded where the run's verdicts are recorded, whether or not a process sample arrived first.
- A watched command that outlives the observed threshold is judged while the first process sample is still outstanding; judged by the engine's own tests.
- With no process sample available at the moment of judgement, a verdict is produced from the watched process itself; judged by the engine's own tests.
- The watch stays in force up to the moment of judgement and that verdict appears where the run's verdicts are recorded; judged by the engine's own tests.

### 2. Evidence collection bounded to a single check cycle
- Collecting evidence for one judgement finishes within the interval of a single check cycle, so a slow or unresponsive collection cannot postpone that judgement past its next scheduled check.
- Evidence collection for one judgement finishes inside a single check cycle and the judgement still takes place at its next scheduled check; judged by the engine's own tests.

### 3. Progress comparison on each run's own share of the conversation stream
- Comparing two independent runs of the same work inside one project compares what each run itself produced and nothing else.
- Each run in that comparison sees only its own share of the project's conversation stream, so turns produced by the other run never appear as that run's output.
- The comparison reports neither a duplicate nor a missing turn caused by one run seeing the other run's turns, so reader independence is verified on its own evidence.
- Every assertion the comparison already carried remains in force and continues to hold.
- Two independent runs of the same work inside one project are compared on what each run produced, and neither a duplicate nor a missing turn is reported for either run; judged by the engine's own tests.
- Every assertion the progress comparison already carried is still present and holding after the change; judged by the engine's own tests and by reading the change as a whole.

### 4. Preserved message behaviour and a clean engine
- The engine's whole test collection passes, including those of the watch judgement and of the progress comparison, and every engine source is free of compilation errors.
- The behaviour of the mid-cycle owner message is unchanged by this work.
- The engine's whole test collection passes and every engine source is free of compilation errors; judged by the engine's own tests and by the absence of compilation errors.
- The mid-cycle owner message behaves exactly as it did before this work; judged by reading the change as a whole and by the tests that cover that message.

## End-to-end Scope

—

## Scope Boundaries

- Judging a watched command that outlives the observed threshold even when evidence collection is slow or has produced no sample yet
- Using the watched process itself as the evidence when no sample has landed at the moment of judgement
- Keeping the watch in force until after the verdict is produced, and recording that verdict
- Bounding evidence collection so a judgement still takes place at its next scheduled check
- Comparing two independent runs of the same work inside one project on what each run itself produced
- Giving each run its own share of the project's conversation stream so reader independence is verified without a false duplicate
- Preserving every assertion the progress comparison already carried
- Keeping the engine's whole test collection passing and every engine source free of compilation errors
- Changing any behaviour of the mid-cycle owner message
- Changing the reasoning, role or prompt of the liveness judgement itself
- Changing the recorded rule that a command which cannot be judged stops after consecutive checks without a verdict
- Changing the recorded rule about how long a watch survives
- Adding, removing or weakening assertions of the progress comparison
- Adding or changing any end-to-end surface, scenario or user-facing behaviour
- Changing release versions or publication policy

## Risks

- A bound on evidence collection chosen too tightly could discard usable evidence and produce a verdict from the watched process alone where a sample would have been available, lowering the quality of the judgement without failing anything.
- The existing coverage might reach the new behaviour only indirectly; without a case where the first sample is genuinely outstanding, the defect could return unnoticed.
- Giving each run its own share of the conversation stream could hide a genuine duplicate the original assertions were meant to catch, if the separation is applied more widely than the comparison needs.
- The judgement path and the mid-cycle owner message path may share behaviour, and a change made for the judgement could silently alter the message.
- Fixating on a single slow-host observation instead of the general rule could produce a narrow workaround that leaves the judgement unreachable in other slow conditions.

## Open Questions

- None.

## Assumptions

- The two behaviours are already implemented; this task brings them into the engine as one finished behaviour set rather than re-deriving them.
- The bound on evidence collection is chosen so that a judgement still happens at its next scheduled check even when the machine is loaded; the exact bound is left to the developer within that outcome.
- How each run is given only its own share of the conversation stream is a detail of the comparison itself and is left to the developer, as long as no other run's turns appear as its output.
- Where the intent was silent on wording, the vocabulary already used for the judgement of watched commands and for progress verification is reused instead of introducing new terms.
- The compilation outcome refers to the engine's existing whole-package compilation of its sources, not to any new check.

## Related Documents

- docs/liveness.md
- FORGEL.md
- AGENTS.md
- docs/engine-behaviour.md

## Revision History

- 1.0.0 — initial specification: reachable and recorded judgement of long-running watched commands, bounded evidence collection, and progress comparison of two independent runs on each run's own share of the conversation stream with every existing assertion preserved.
- 1.0.1 — grouped requirements and acceptance into cohesive work packages; removed process and implementation detail from the specification.
- 1.0.2 — gave every work package a title and restored a complete, consistent package set.
