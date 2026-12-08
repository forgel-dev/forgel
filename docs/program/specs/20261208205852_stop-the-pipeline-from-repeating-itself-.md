# Task Spec: Stop the pipeline from repeating itself at the approval gate

## Document Information

| Field | Value |
|-------|-------|
| Feature | Stop the pipeline from repeating itself at the approval gate |
| Project | — |
| Task | `20261208205852_stop-the-pipeline-from-repeating-itself-` |
| Plan | `20261207103924_make-the-forgel-code-terminal-client-cho` |
| Repository | `main` |
| Status | Specification |
| Version | 1.0.0 |
| Created | 2026-12-08T20:58:52+00:00 |
| Source | Plan `20261207103924_make-the-forgel-code-terminal-client-cho` |
| Author | Forgel requirements writer |

## Research

—

## Overview

A project that has advanced through its pipeline and is waiting at the staging approval gate does not settle. The run replays the pipeline from its first stage over and over — intake, jurisdiction, planning, specification, development, review, QA, acceptance, audit, approval awaiting staging approval, approval, done, and then intake again — instead of reaching its end. After an approval is recorded and the pipeline completes, the project must stay at the outcome it reached and start no further work until the owner asks for it. The engine's own end-to-end verification of this behaviour therefore never ends green.

**Outcome:** The pipeline runs its stages once, ends green at the outcome the project actually reached, and stays there. A project parked at the staging approval gate runs only its remaining stages once the decision is recorded and then settles; later engine activity starts no new pipeline work for it. The engine's self-hosting verification is green and shows every stage once.

## Product Intent

Forgel is an autonomous studio whose pipeline is a state machine with one successor per stage and a resumable checkpoint. A pipeline that replays itself from the beginning cannot be trusted to finish anything, and the self-hosting milestone depends on the engine finishing work on itself. The verification must reach its end and stay there.

## User Experience

The owner starts the engine's self-hosting verification and watches the stages go by once, in order, ending at the outcome the project actually reached. When that outcome is the staging approval gate, the run stops there and waits. Once the owner records the decision, the run continues from that point, completes the remaining stages and finishes. Afterwards the engine is quiet: nothing restarts, no stage is shown again, and the project remains where it ended until the owner asks for the next piece of work.

## Roadmap

—

## Goals

- The pipeline stops replaying itself and completes its remaining stages once a staging decision is recorded.
- A project settles at the outcome it reached and starts nothing on its own afterwards.
- The engine's self-hosting verification ends green and shows every stage once.

## Non-Goals

- Changing the human approval gates, their scopes, or the rule that the pipeline never reaches its terminal outcome without a recorded decision.
- Changing task-level acceptance, review or QA semantics.
- Redesigning the stage sequence: no stage is added, removed or reordered.
- Changing how a deliberately started new cycle of work is created for reconciliation or replanning.
- Any change to the client, its installation or its command contract.

## User Decisions

| ID | Decision | Source |
|----|----------|--------|
| — | The engine itself may be changed in this line of work when that is required to reach the agreed behaviour, and such changes are justified in the task report. | docs/program/decisions.md D-017, D-022, D-026 |
| — | Tests that read documentation text are forbidden; correctness of documentation is judged by reading it. | docs/program/decisions.md D-023 |

## Functional Requirements

- **FR-1**: When a staging approval decision is recorded for a project parked at the approval gate, the pipeline continues from the point where it was parked and runs only the stages that remain.
- **FR-2**: A stage that has already completed in the same cycle of work is not executed again, neither later in the same run nor in a later run of that cycle.
- **FR-3**: The pipeline reaches its terminal outcome for the cycle and the run that drove it ends green instead of returning to the first stage.
- **FR-4**: The staging approval gate stays a hard stop: without a recorded decision the remaining stages do not run and the project stays parked, and only a recorded decision lets them run.
- **FR-5**: Once a project has reached its terminal outcome for a cycle, later engine activity starts no stage for it, creates no new cycle of work and leaves the recorded outcome unchanged.
- **FR-6**: A project waiting at the staging approval gate without a recorded decision also starts no pipeline work of its own while it waits.
- **FR-7**: Settling never blocks deliberate work: when the owner asks for further work on a settled project, that work starts normally.
- **FR-8**: A project that has settled reports the outcome it reached rather than an in-progress stage.
- **FR-9**: The engine's self-hosting verification drives one project through the pipeline across a recorded staging decision and observes every stage once, and it turns red when a stage repeats, when the run returns to the first stage, or when a settled project starts new work on its own.

## User Stories

- As the owner, I want the pipeline to run its stages once and end, so that I can trust it to finish work instead of looping forever.
- As the owner, I want a project parked at the staging approval gate to stay parked until I decide and to continue from that point once I decide, so that my decision is the only thing that moves it.
- As the owner, I want a project that reached its outcome to stay there and start nothing on its own, so that the engine does not spend work I did not ask for.

## Acceptance Criteria

- **AC-1**: Driving a project past a recorded staging decision shows each stage once, in the pipeline's order, ending at the terminal outcome: no stage appears a second time and the run does not return to the first stage.
- **AC-2**: After a recorded decision the remaining stages run and the run ends green.
- **AC-3**: With no recorded decision, the same drive leaves the project parked at the approval gate and runs no further stage.
- **AC-4**: Repeated engine activity over a project that reached its terminal outcome records no new stage and leaves its outcome unchanged.
- **AC-5**: Repeated engine activity over a project parked at the gate with no decision records no new stage and leaves it parked, while a settled project still runs newly requested work.
- **AC-6**: The engine's self-hosting verification observes each stage once and a settled project, and is green; a repeated stage, a return to the first stage or new self-started work turns it red.

## Work Packages

### 1. Pipeline continues after the gate decision and finishes
- When a staging approval decision is recorded for a project parked at the approval gate, the pipeline continues from the point where it was parked and runs only the stages that remain.
- A stage that has already completed in the same cycle of work is not executed again, neither later in the same run nor in a later run of that cycle.
- The pipeline reaches its terminal outcome for the cycle and the run that drove it ends green instead of returning to the first stage.
- Driving a project past a recorded staging decision shows each stage once, in the pipeline's order, ending at the terminal outcome: no stage appears a second time and the run does not return to the first stage.
- After a recorded decision the remaining stages run and the run ends green.

### 2. The approval gate remains a hard stop
- The staging approval gate stays a hard stop: without a recorded decision the remaining stages do not run and the project stays parked, and only a recorded decision lets them run.
- With no recorded decision, the same drive leaves the project parked at the approval gate and runs no further stage.

### 3. A project settles at its outcome and starts nothing on its own
- Once a project has reached its terminal outcome for a cycle, later engine activity starts no stage for it, creates no new cycle of work and leaves the recorded outcome unchanged.
- A project waiting at the staging approval gate without a recorded decision also starts no pipeline work of its own while it waits.
- Settling never blocks deliberate work: when the owner asks for further work on a settled project, that work starts normally.
- A project that has settled reports the outcome it reached rather than an in-progress stage.
- Repeated engine activity over a project that reached its terminal outcome records no new stage and leaves its outcome unchanged.
- Repeated engine activity over a project parked at the gate with no decision records no new stage and leaves it parked, while a settled project still runs newly requested work.

### 4. The self-hosting verification proves one pass and a settled project
- The engine's self-hosting verification drives one project through the pipeline across a recorded staging decision and observes every stage once, and it turns red when a stage repeats, when the run returns to the first stage, or when a settled project starts new work on its own.
- The engine's self-hosting verification observes each stage once and a settled project, and is green; a repeated stage, a return to the first stage or new self-started work turns it red.

## End-to-end Scope

—

## Scope Boundaries

- The pipeline continues from the stage where it was parked once a staging approval decision is recorded, instead of beginning again from the first stage.
- A stage that already completed in the same cycle of work is not executed a second time.
- The pipeline reaches its terminal outcome and the run that drove it ends green.
- A project parked at the staging approval gate without a recorded decision starts no pipeline work of its own.
- A project that reached its terminal outcome stays at that outcome across later engine activity and starts no new work on its own.
- Work the owner explicitly asks for after a project settled still starts normally.
- The engine's self-hosting verification drives the pipeline to its end and is green.
- Changing the human approval gates, their scopes, or the rule that the pipeline never reaches its terminal outcome without a recorded decision.
- Changing task-level acceptance, review or QA semantics.
- Redesigning the stage sequence: no stage is added, removed or reordered.
- Changing how a deliberately started new cycle of work is created for reconciliation or replanning.
- Any change to the client, its installation or its command contract.

## Risks

- The replay may come from the project's own position being reset rather than from completed stages being misread; a change that only hides repeated output would leave the work repeating and would not satisfy the evidence.
- Reaching the end by treating the gate as satisfied automatically would make the run green while destroying the human gate; review must reject that.
- More than one path can drive the pipeline, and fixing only one leaves the replay reachable from the others.
- The same state machine serves deliberately started reconciliation and replanning cycles; over-tightening continuation could stop legitimate re-runs.
- Existing checks encode the parked behaviour; if the defect lies in those checks rather than in the engine, a change that satisfies them may not remove the replay the owner sees.

## Open Questions

- None.

## Assumptions

- The outcome a project settles at may be the staging approval gate itself when no decision is recorded; settling does not require reaching the terminal stage without a human decision.
- Work deliberately requested by the owner, by a scheduled release or by a recorded decision is a valid start and is not the replay described here.
- The repeating stages the owner reports belong to the engine's own pipeline for one project, so the evidence is the engine's self-hosting verification rather than the client's terminal verification.
- Later engine activity means its normal repeated passes over projects that have work; a project that settled simply has no work.
- A deliberately started new cycle of work for reconciliation or replanning is a legitimate start and is not the replay described here.

## Related Documents

- PLAN.md
- FORGEL.md
- AGENTS.md
- docs/engine-behaviour.md
- docs/program/decisions.md

## Revision History

- 1.0.0 — initial specification for stopping the pipeline from repeating itself at the approval gate.
- 1.1.0 — requirements, acceptance, constraints, goals, user stories, risks and assumptions restated as observable behaviour only; requirements and acceptance grouped into four work packages.
- 1.2.0 — work packages given explicit titles.
