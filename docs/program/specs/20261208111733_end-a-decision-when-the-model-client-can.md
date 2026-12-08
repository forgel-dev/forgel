# Task Spec: End a decision when the model client cannot answer

## Document Information

| Field | Value |
|-------|-------|
| Feature | End a decision when the model client cannot answer |
| Project | — |
| Task | `20261208111733_end-a-decision-when-the-model-client-can` |
| Plan | `20261207103924_make-the-forgel-code-terminal-client-cho` |
| Repository | `main` |
| Status | Specification |
| Version | 1.0.0 |
| Created | 2026-12-08T11:17:33+00:00 |
| Source | Plan `20261207103924_make-the-forgel-code-terminal-client-cho` |
| Author | Forgel requirements writer |

## Research

—

## Overview

The engine's decision and failure-handling path does not terminate when the model client cannot produce a usable answer. Once the client can no longer answer it reports an error, that error is not treated as the end of the step, and the only condition that would stop the loop never becomes true. The result is a decision that repeats the same request without bound: every test that reaches such a decision never returns, the suite spins at full CPU for minutes and is killed, and no run ever finishes. An earlier attempt to deliver this outcome is recorded as done, yet the behaviour is unchanged, so that record cannot be used as evidence.

**Outcome:** A decision or failure-handling step that cannot obtain a usable answer ends with a recorded failure instead of asking the same client again without bound. The repository's own checks run the whole suite to completion, nothing keeps running after the available answers are used up, and the failure the engine records names the real cause so the owner can act on it.

## Product Intent

The engine must always bring work to a definite, recorded end state. A step that cannot be completed because the model cannot answer is a failure of that step, reported as such, never an unbounded repetition that consumes the machine and stalls the whole pipeline. The owner judges this work by whether the whole suite runs through, not by any earlier claim that it was already delivered.

## User Experience

The owner starts the repository's own checks and gets a finished run with a normal result instead of a run that hangs, spins a core for minutes and is killed. When such a failure happens in real work, the owner sees a task that ended as failed with a reason saying the model produced no usable answer, and the work either moves on or waits for a decision instead of stalling silently.

## Roadmap

—

## Goals

- A step whose answer cannot be obtained ends with a recorded failure instead of an unbounded repeat
- The whole suite finishes with nothing left running once the available answers are used up
- The recorded failure names the real cause so the owner can act on it
- No behaviour or check that works today is lost in the process

## Non-Goals

- Changing the engine's project selection, planning or release policy
- Changing what a successful model answer means or how a successful step is processed
- Changing the model provider, its protocol or the shape of model requests and responses
- Changing how failures other than a model that cannot answer are retried
- Adding new user-facing surfaces, clients or notifications
- Rewriting documentation content beyond what review of the change decides

## User Decisions

| — | No explicit user decisions were recorded in this conversation. | — |

## Functional Requirements

- **FR-1**: When the model client cannot supply a usable answer for a step, that step ends with a recorded failure; the same request is never repeated without a bound.
- **FR-2**: An error reported by the model client while producing an answer is handled as the failure of the current step and recorded; it neither escapes unrecorded nor causes an immediate identical repeat.
- **FR-3**: Repeated attempts on a step whose answer cannot be obtained are limited by the engine's own limit on repeated attempts, and once that limit is reached the step ends as failed instead of continuing to ask.
- **FR-4**: The failure recorded for such a step states the real cause in terms the owner can act on — that the model produced no usable answer or that the client reported an error — rather than a generic or misleading reason.
- **FR-5**: The whole suite runs to completion once the available model answers are used up; nothing keeps running, spinning or waiting afterwards.
- **FR-6**: The result is judged by what is observed now; the earlier recorded completion of the same outcome is not evidence and does not substitute for it.
- **FR-7**: Existing passing behaviour is preserved: steps that do obtain a usable answer, and steps that already end in their other failure states, behave as they do today, and no existing check is removed, skipped or weakened to make the suite finish.

## User Stories

- As the owner, I want a step whose model answer cannot be obtained to end as a recorded failure so that the engine never burns the machine repeating a request that cannot succeed.
- As the owner, I want the whole suite to run through so that I can trust its result instead of watching it hang and be killed.
- As the owner, I want the recorded failure to tell me the real cause so that I know what to change rather than guessing.
- As the owner, I want the result judged by what happens now, not by an earlier claim that this was already delivered.

## Acceptance Criteria

- **AC-1**: The whole suite completes on its own and reports its normal result; the run is not killed before it finishes.
- **AC-2**: Nothing keeps running, spinning at full CPU or waiting after the available model answers are used up.
- **AC-3**: A step whose answer cannot be obtained ends as failed with a recorded reason that names the missing model answer or the reported client error as the cause.
- **AC-4**: A step whose answer cannot be obtained is attempted no more times than the engine's own limit allows and then stops.
- **AC-5**: Steps that do obtain a usable answer, and steps that already end in their other failure states, behave as before the change.
- **AC-6**: No existing check is deleted, skipped or weakened, and documentation is judged by reading it rather than by an automated check.

## Work Packages

### 1. A decision that cannot be answered reaches a bounded end
- When the model client cannot supply a usable answer for a step, that step ends with a recorded failure; the same request is never repeated without a bound.
- An error reported by the model client while producing an answer is handled as the failure of the current step and recorded; it neither escapes unrecorded nor causes an immediate identical repeat.
- Repeated attempts on a step whose answer cannot be obtained are limited by the engine's own limit on repeated attempts, and once that limit is reached the step ends as failed instead of continuing to ask.
- A step whose answer cannot be obtained is attempted no more times than the engine's own limit allows and then stops.

### 2. The recorded failure names the real cause
- The failure recorded for such a step states the real cause in terms the owner can act on — that the model produced no usable answer or that the client reported an error — rather than a generic or misleading reason.
- A step whose answer cannot be obtained ends as failed with a recorded reason that names the missing model answer or the reported client error as the cause.

### 3. The whole suite finishes once the available answers run out
- The whole suite runs to completion once the available model answers are used up; nothing keeps running, spinning or waiting afterwards.
- The result is judged by what is observed now; the earlier recorded completion of the same outcome is not evidence and does not substitute for it.
- The whole suite completes on its own and reports its normal result; the run is not killed before it finishes.
- Nothing keeps running, spinning at full CPU or waiting after the available model answers are used up.

### 4. Nothing that already worked is lost
- Existing passing behaviour is preserved: steps that do obtain a usable answer, and steps that already end in their other failure states, behave as they do today, and no existing check is removed, skipped or weakened to make the suite finish.
- Steps that do obtain a usable answer, and steps that already end in their other failure states, behave as before the change.
- No existing check is deleted, skipped or weakened, and documentation is judged by reading it rather than by an automated check.

## End-to-end Scope

—

## Scope Boundaries

- Termination of a decision or failure-handling step when the model client produces no usable answer
- Handling an error reported by the model client as the end of the step rather than as a reason to ask again
- Limiting repeated attempts on the same step by the engine's own limit on repeated attempts
- A recorded, legible failure for the step, attributable and visible to the owner
- The whole suite completing once the available model answers are used up
- Withdrawing reliance on the earlier recorded completion of this outcome as evidence
- Changing the engine's project selection, planning or release policy
- Changing what a successful model answer means or how a successful step is processed
- Changing the model provider, its protocol or the shape of model requests and responses
- Changing how failures other than a model that cannot answer are retried
- Adding new user-facing surfaces, clients or notifications
- Rewriting documentation content beyond what review of the change decides

## Risks

- An earlier attempt at this outcome is recorded as done while the behaviour is unchanged; trusting that record or the code it produced could let the same loop survive.
- Treating a client error as the end of a step could also swallow a genuine transient failure that bounded retries were meant to absorb; the bound must come from the engine's own limit, not from abandoning attempts altogether.
- The unhandled path may exist in more than one place along the decision and failure-handling route, so ending only the first leaves another loop reachable from a different path.
- The suite may still take long for reasons unrelated to this loop, which would look like the same defect after the fix.
- Shortening or skipping checks to obtain a green run would break the constraint and would be rejected on review.
- A run that never reaches the exhaustion path may pass while the defect stays hidden, so the evidence must come from the suite finishing as a whole.

## Open Questions

- None.

## Assumptions

- The engine already limits how many times a step may be attempted, and this work makes a model that cannot answer obey that limit instead of repeating without bound.
- A model that cannot answer covers both the case where the client reports an error after it has no answer left and the case where no usable answer is produced at all.
- The recorded failure uses the project's existing durable record of a step or task outcome, so no new record type is introduced.
- The precedence between the engine's limit on repeated attempts and its other termination conditions stays as already defined; this work only guarantees that a model that cannot answer always reaches a definite end.
- A run that supplies the answers its own path needs can only support, never replace, the evidence that the whole suite finishes and that the recorded failure is legible.

## Related Documents

- PLAN.md
- AGENTS.md
- FORGEL.md
- docs/engine-behaviour.md
- docs/engine-behaviour-audit.md
- docs/liveness.md

## Revision History

- 1.0.0 — Initial specification: a decision or failure-handling step that cannot obtain a model answer ends with a recorded failure bounded by the engine's own limit on repeated attempts, the whole suite finishes with nothing left running once the available answers are used up, and the earlier recorded completion is not treated as evidence.
- 1.1.0 — Requirements and acceptance regrouped into work packages of at most four acceptance criteria each; implementation detail, commands and runtime steps removed from requirements, acceptance, constraints, goals, user stories, risks and assumptions; documentation left to review.
- 1.2.0 — Every work package given an explicit title; indices kept as whole numbers and each appearing exactly once.
- 1.3.0 — Constraints restated as observable behaviour only; the reference to other repositories removed.
