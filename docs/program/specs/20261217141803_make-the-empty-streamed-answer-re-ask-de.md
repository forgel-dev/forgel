# Task Spec: Make the empty-streamed-answer re-ask deterministic and the unit suite green

## Document Information

| Field | Value |
|-------|-------|
| Feature | Make the empty-streamed-answer re-ask deterministic and the unit suite green |
| Project | — |
| Task | `20261217141803_make-the-empty-streamed-answer-re-ask-de` |
| Plan | `` |
| Repository | `main` |
| Status | Specification |
| Version | 1.0.0 |
| Created | 2026-12-17T14:37:51+00:00 |
| Source | Plan `` |
| Author | Forgel requirements writer |

## Research

—

## Overview

When the model service delivers an answer that carries no content, the engine's handling of it is not deterministic: the same empty answer can provoke more than one further request, or leave the work waiting with no request made at all, while the engine's own tests report failing cases that prevent the change from being trusted or accepted.

**Outcome:** An answer that arrives with no content makes the engine ask the model service again exactly once for that answer, the run's own record shows exactly that one further request and nothing extra, the work continues from the answer that comes back, no limit or counter interrupts the development loop, and the engine's own tests report no failing case.

## Product Intent

The process requires that work never ends on an answer that carried no usable content: the answer is asked again and the run goes on, without a counter that interrupts development. That re-ask has to be deterministic and truthfully recorded, so the report of a run shows what was asked and what was answered, and the engine's own test evidence must be green so later changes rest on a trustworthy baseline.

## User Experience

The owner sees a release move forward after a model answer arrives empty instead of the run ending or stalling, and the report of the run shows one further request for that answer rather than duplicated or missing requests. No new interruption appears in the course of a long release.

## Roadmap

—

## Goals

- An answer that arrives with no content is asked again exactly once and the work continues.
- The run's own record shows exactly one further request for that answer and nothing extra.
- Answers carrying content are unaffected and are never asked again.
- The engine's own test evidence reports no failing case, without anything being removed, skipped or weakened.
- No attempt limit or retry counter is introduced that interrupts the development loop.

## Non-Goals

- Changing the existing handling of answers that arrive as markup rather than as usable content.
- Changing how the engine talks to model services, or how other answers are interpreted.
- Introducing any attempt limit, retry counter or repeated-action counter that interrupts the development loop.
- Changing stages, stage ownership, gates, release policy or any agent's role boundary.
- Adding, removing or rewriting documentation, or adding any automated check that reads documentation text.
- Changing the interactive Forgel Code client.

## User Decisions

| ID | Decision | Source |
|----|----------|--------|
| — | D-085: No hard limits or retry counters that interrupt the development loop may be introduced. | Owner's message: «Никаких жёстких лимитов и счётчиков повторов, прерывающих цикл разработки, не вводить.» |
| — | D-113: An unreleased release is always driven to completion; a markup-style answer is asked again; these rules are not reverted to an early decision stop, a controller backoff or a terminal pre-release state. | FORGEL.md (recorded owner decision) |
| — | D-125: Unit tests belong to the repository gate; the environment contract declares build, setup and end-to-end gates only, and the release audit runs each repository's unit suite once. | FORGEL.md (recorded owner decision) |

## Functional Requirements

- **FR-1**: When the model service delivers an answer that carries no content, the engine asks the model service again exactly once for that answer and continues the work from the answer obtained by that further request.
- **FR-2**: The run's own record of requests and answers contains exactly one further request for an empty answer: no second additional request is recorded for that same answer, and the accepted answer is recorded once.
- **FR-3**: An answer that carries no content never ends the run and never leaves the work waiting for a request that is not made: once the single further request has been answered, the work reaches its next step.
- **FR-4**: An answer that does carry content — a plain reply or a structured action — is not asked again, and the work proceeds with it as it did before this change.
- **FR-5**: The engine's own test evidence completes with no failing case, and no existing check is removed, skipped, weakened or replaced by a weaker assertion to reach that state.
- **FR-6**: No attempt limit, retry counter or repeated-action counter is introduced that ends the work early; work continues until a result is reached or an already accepted stopping cause applies, and an answer is asked again per answer, not against a global count.

## User Stories

- As the owner, I want an answer that arrives with no content to be asked again once, so that a release keeps moving instead of stopping on an empty answer.
- As the owner, I want the report of a run to show exactly one further request for that answer, so that the report can be trusted.
- As a maintainer, I want the engine's own checks to report no failing case without anything being weakened, so that later changes rest on a dependable baseline.

## Acceptance Criteria

- **AC-1**: A model service that returns an answer with no content causes the engine to ask again exactly once, and no further request beyond that one is made for that answer.
- **AC-2**: After the single further request is answered, the work reaches its next step; the run is neither ended nor left waiting.
- **AC-3**: An answer carrying content is not asked again, and the work proceeds with it as before.
- **AC-4**: The run's own record shows one further request for an empty answer, neither duplicated nor missing.
- **AC-5**: The engine's own test evidence reports no failing case.
- **AC-6**: No attempt limit, retry counter or repeated-action counter that interrupts the development loop is present in the delivered behaviour.
- **AC-7**: No existing check of the affected behaviour is removed, skipped or weakened.

## Work Packages

### 1. Ask an empty answer again exactly once and keep working
- When the model service delivers an answer that carries no content, the engine asks the model service again exactly once for that answer and continues the work from the answer obtained by that further request.
- An answer that carries no content never ends the run and never leaves the work waiting for a request that is not made: once the single further request has been answered, the work reaches its next step.
- An answer that does carry content — a plain reply or a structured action — is not asked again, and the work proceeds with it as it did before this change.
- A model service that returns an answer with no content causes the engine to ask again exactly once, and no further request beyond that one is made for that answer.
- After the single further request is answered, the work reaches its next step; the run is neither ended nor left waiting.
- An answer carrying content is not asked again, and the work proceeds with it as before.

### 2. The run's record shows exactly one further request
- The run's own record of requests and answers contains exactly one further request for an empty answer: no second additional request is recorded for that same answer, and the accepted answer is recorded once.
- The run's own record shows one further request for an empty answer, neither duplicated nor missing.

### 3. Test evidence is green and nothing is weakened
- The engine's own test evidence completes with no failing case, and no existing check is removed, skipped, weakened or replaced by a weaker assertion to reach that state.
- The engine's own test evidence reports no failing case.
- No existing check of the affected behaviour is removed, skipped or weakened.

### 4. No interruption counters are introduced
- No attempt limit, retry counter or repeated-action counter is introduced that ends the work early; work continues until a result is reached or an already accepted stopping cause applies, and an answer is asked again per answer, not against a global count.
- No attempt limit, retry counter or repeated-action counter that interrupts the development loop is present in the delivered behaviour.

## End-to-end Scope

—

## Scope Boundaries

- Handling of an answer that arrives with no content: asking the model service again and continuing the work from the answer obtained.
- Truthful recording, in the run's own record of requests and answers, of that single further request.
- Restoring the engine's test evidence so no case fails, without weakening anything.
- Changing the existing handling of answers that arrive as markup rather than as usable content.
- Changing how the engine talks to model services, or how other answers are interpreted.
- Introducing any attempt limit, retry counter or repeated-action counter that interrupts the development loop.
- Changing stages, stage ownership, gates, release policy or any agent's role boundary.
- Adding, removing or rewriting documentation, or adding any automated check that reads documentation text.
- Changing the interactive Forgel Code client.

## Risks

- A one-time re-ask per answer could be built as, or mistaken for, a global retry counter, which contradicts the recorded owner decision forbidding limits that interrupt the development loop.
- The further request could be recorded twice — once where the reply arrives in parts and once where the re-ask happens — breaking the criterion that no extra request is recorded.
- Accepting an empty answer as a valid empty result would make the evidence green while silently ending the work, breaking the continuation requirement.
- Failing cases unrelated to this change from earlier work in the release may remain; leaving them failing keeps the task unverified, while deleting them would violate the no-weakening constraint.
- The existing handling of markup answers could be altered inadvertently while changing the empty-answer path, which is out of scope.

## Open Questions

- None.

## Assumptions

- An answer counts as empty when the model service finishes the reply having delivered no content at all; this is distinct from an answer that carries markup or an unusable shape.
- The re-ask is meant per answer: each empty answer gets at most one further request, and the rule is not a global count of attempts.
- A model service that does not deliver a reply in parts uses another path; the empty-answer case concerns the reply that arrives in parts, which the checks exercise against a service that returns no content.
- Failing cases already present in the engine's own checks from earlier work in this release are part of what this change makes pass, by correcting the product or the premise of the check rather than by deletion or weakening.
- The run's own record is the authoritative account of how many requests were made for an answer.

## Related Documents

- FORGEL.md
- AGENTS.md
- PLAN.md

## Revision History

- 1.0.0 — initial specification of the deterministic empty-answer re-ask and green engine test evidence.
- 1.1.0 — regrouped requirements and acceptance into four cohesive work packages, with no package covering more than four acceptance criteria, and removed implementation detail from the behavioural sections.
- 1.2.0 — titled each work package.
