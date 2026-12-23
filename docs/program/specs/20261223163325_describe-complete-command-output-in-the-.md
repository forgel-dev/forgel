# Task Spec: Describe complete command output in the project documentation

## Document Information

| Field | Value |
|-------|-------|
| Feature | Describe complete command output in the project documentation |
| Project | — |
| Task | `20261223163325_describe-complete-command-output-in-the-` |
| Plan | `20261223162001_user-messages-handled-inside-the-daemon-` |
| Repository | `main` |
| Status | Specification |
| Version | 1.0.0 |
| Created | 2026-12-23T20:30:43+00:00 |
| Source | Plan `20261223162001_user-messages-handled-inside-the-daemon-` |
| Author | Forgel requirements writer |

## Research

—

## Overview

The product documentation that states what the agent working a task is shown still presents a single observation of one step as arriving whole and as being carried whole into the handoff state, describes recall only by step count, and states that every observation in the handoff state arrives whole. The delivered behaviour pages any single observation of one step — command output, file content, search results — that exceeds one page through the same standard pagination mechanism the product uses for its other contexts: the prompt carries the first page, the tail page and a manifest; any page is requested through an action without repeating the work; recall reads observations page by page by character range; and the handoff state never carries an observation that exceeds the context budget. Left uncorrected, the documentation states a behaviour the product does not deliver and hides how the end of a long observation is reached.

**Outcome:** The product documentation describes the delivered behaviour for long single-step observations: any observation of one step — command output, file content, search results — that exceeds one page reaches the working agent page by page through the same standard pagination mechanism used for the product's other contexts, with the first and the tail page and a manifest in the prompt; any page is requested through an action without running the command again; the full output stays stored and reachable page by page; recall reads observations page by page by character range rather than only by step count; and the handoff state never carries an observation exceeding the context budget, so an output larger than the context window never causes an endless handoff. No passage still delivers an observation whole into the model's context or into the handoff state. The change contains documentation text only; its correctness is established by reading it.

## Product Intent

The product's documentation is the binding statement of its behaviour, and a reader must be able to trust it as what the product really does. The owner requires that documentation describe paginated delivery of long single-step observations to the working agent, paginated recall and the bounded handoff state, and never present an observation as delivered whole into the context or into the handoff state. This task closes the gap between that delivered behaviour and the written statement of it.

## User Experience

A reader of the product documentation — the owner, a contributor or a reviewer — reads the account of what the agent working a task observes of a step and learns that a single observation longer than one page arrives as its first page, its tail page and a manifest stating how large it is, how many pages it has and how to ask for any page; that any page is asked for through an action without repeating the work; that recall reads stored observations by character range, page by page, not only by step count; and that the state carried into a new session never holds an observation bigger than the context budget, so an oversized output cannot keep a task handing over forever. The reader finds no passage saying an observation arrives whole in the prompt or sits whole in the handoff state.

## Roadmap

—

## Goals

- State that any single observation of one step — command output, file content, search results — that exceeds one page is delivered to the working agent page by page through the same standard pagination mechanism used for the product's other contexts.
- State that the prompt carries the first page and the tail page of such an observation together with a manifest giving its full size, its page count and how to request any page.
- State that any page is requested through an action without running the command again, and that the full output stays stored and reachable page by page.
- State that recall reads observations page by page by character range, not only by step count.
- State that the handoff state never carries an observation that exceeds the context budget, and that an output larger than the context window never causes an endless handoff.
- Remove or correct every passage that delivers an observation whole into the model's context or into the handoff state.
- Keep the corrected text in agreement with the delivered behaviour and judged by reading it.

## Non-Goals

- Changing the product's observation-delivery, recall or handoff behaviour, or any implementation of them; that behaviour is delivered by the other tasks of this release.
- Changing the product itself in any way; the correction is text only.
- Rewriting recorded decisions, process rules or project instruction texts.
- Adding, requiring or accepting any automated check that reads a documentation file.
- Describing internal structure, layout, algorithm steps, page sizes or budgets, timings, runtime bounds, measurements or local environment specifics beyond the behaviour boundary the statement itself declares.
- Rewriting documentation of behaviour this release does not change, except where a passage there states or implies that an observation arrives whole in the context or in the handoff state.
- Requirements of the previous specification the owner did not restate: exit-code reporting, retention of a failed command's output as an artifact, and any other command-output requirement not covered by the shared long-observation requirement.
- Any change to the separate client product.
- The other scope of this release — the daemon interface, removal of the legacy bot, test-progress reporting, watchdog behaviour — which belongs to other tasks.

## User Decisions

| ID | Decision | Source |
|----|----------|--------|
| — | Any single observation of one step — command output, file content, search results — that exceeds one page is delivered to the model page by page through the same standard pagination mechanism used for the other contexts; the prompt receives the first and the tail page plus a manifest giving full size, page count and how to request any page; any page is requested through an action without re-running the command; the full output stays stored and reachable page by page; recall reads observations page by page by character range, not only by step count; the handoff state never carries an observation that exceeds the context budget; an output larger than the context window never causes an endless handoff. | Owner's respec instruction replacing this task's functional requirements (shared long-observation requirement). |
| — | The documentation must describe paginated delivery of long observations to the working agent, paginated recall and the bounded handoff state, and must remove wording that contradicts this, such as delivering an observation whole into the context or into the handoff state. | Owner's respec instruction, task-specific work. |
| — | Documentation is text; automated tests that read documentation files are forbidden and documentation correctness is established by review of the text. | Recorded owner decisions on the rule prohibiting documentation tests (D-123, D-143). |
| — | Documentation states behaviour and contracts and never volatile implementation detail; a requirements document carries no technical detail at all. | Recorded project documentation rules (D-109, D-110). |
| — | Hard character-based truncation of command output is removed; the full output reaches every reading role whole or page by page with the tail reachable, a failed command's full output is kept, and documentation must not describe truncation as normal behaviour. | Owner's replan message of the current release (D-155). |

## Functional Requirements

- **FR-1**: The product documentation states that any single observation of one step — command output, file content, search results — that exceeds one page is delivered to the working agent page by page through the same standard pagination mechanism the product uses for its other paged contexts.
- **FR-2**: The documentation states that the prompt of the working agent carries the first page and the tail page of such an observation together with a manifest giving its full size, its page count and how to request any page.
- **FR-3**: The documentation states that any page of such an observation is requested through an action without running the command again, and that the full output stays stored and reachable page by page.
- **FR-4**: The documentation states that recall reads observations page by page by character range, not only by step count.
- **FR-5**: The documentation states that the handoff state never carries an observation that exceeds the context budget, and that an output larger than the context window never causes an endless handoff.
- **FR-6**: Every passage in the product documentation that states or implies that an observation is delivered whole into the model's context or into the handoff state is removed or corrected, and the corrected wording agrees with the behaviour the product delivers.

## User Stories

- As the owner reading the product documentation, I want the account of what the agent observes of a step to match what the product really does, so that I can trust the statement instead of finding a documented behaviour that no longer holds.
- As a contributor reading the account of what an agent is shown, I want to read that a long single observation arrives page by page with its tail shown and every page reachable, so that I know how the end of a long output is reached.
- As a reviewer, I want the documentation to describe paginated recall and a handoff state bounded by the context budget, so that the contract I rely on explains why a huge output does not loop a task through infinite handoffs.

## Acceptance Criteria

- **AC-1**: Reading the text: the documentation states that any single observation of one step — command output, file content, search results — that exceeds one page is delivered page by page through the same standard pagination mechanism used for the product's other paged contexts.
- **AC-2**: Reading the text: the documentation states that the prompt carries the first page and the tail page of such an observation, together with a manifest giving its full size, its page count and how to request any page.
- **AC-3**: Reading the text: the documentation states that any page is requested through an action without running the command again, and that the full output stays stored and reachable page by page.
- **AC-4**: Reading the text: recall is described as reading observations page by page by character range, not only by step count.
- **AC-5**: Reading the text: the handoff state is described as never carrying an observation that exceeds the context budget, and an output larger than the context window is described as never causing an endless handoff.
- **AC-6**: Reading the whole product documentation: no passage still states or implies that an observation is delivered whole into the model's context or into the handoff state, and the corrected wording agrees with the behaviour the product delivers.

## Work Packages

### 1. Paginated delivery of a long single-step observation in the documentation
- The product documentation states that any single observation of one step — command output, file content, search results — that exceeds one page is delivered to the working agent page by page through the same standard pagination mechanism the product uses for its other paged contexts.
- The documentation states that the prompt of the working agent carries the first page and the tail page of such an observation together with a manifest giving its full size, its page count and how to request any page.
- The documentation states that any page of such an observation is requested through an action without running the command again, and that the full output stays stored and reachable page by page.
- Reading the text: the documentation states that any single observation of one step — command output, file content, search results — that exceeds one page is delivered page by page through the same standard pagination mechanism used for the product's other paged contexts.
- Reading the text: the documentation states that the prompt carries the first page and the tail page of such an observation, together with a manifest giving its full size, its page count and how to request any page.
- Reading the text: the documentation states that any page is requested through an action without running the command again, and that the full output stays stored and reachable page by page.

### 2. Paginated recall and the bounded handoff state
- The documentation states that recall reads observations page by page by character range, not only by step count.
- The documentation states that the handoff state never carries an observation that exceeds the context budget, and that an output larger than the context window never causes an endless handoff.
- Reading the text: recall is described as reading observations page by page by character range, not only by step count.
- Reading the text: the handoff state is described as never carrying an observation that exceeds the context budget, and an output larger than the context window is described as never causing an endless handoff.

### 3. Contradicting wording removed and agreement with the delivered behaviour
- Every passage in the product documentation that states or implies that an observation is delivered whole into the model's context or into the handoff state is removed or corrected, and the corrected wording agrees with the behaviour the product delivers.
- Reading the whole product documentation: no passage still states or implies that an observation is delivered whole into the model's context or into the handoff state, and the corrected wording agrees with the behaviour the product delivers.

## End-to-end Scope

—

## Scope Boundaries

- Correct the product documentation that describes what the agent that works a task is shown, so that its account of a single observation of one step matches the delivered behaviour.
- State paginated delivery of long single-step observations — command output, file content, search results — through the same standard pagination mechanism as the other contexts: first page, tail page and manifest with full size, page count and how to request any page; access to any page through an action without repeating the work; and the full output stored and reachable page by page.
- State that recall reads observations page by page by character range, not only by step count.
- State that the handoff state never carries an observation exceeding the context budget, so an output larger than the context window never causes an endless handoff.
- Remove or correct every passage that states or implies an observation is delivered whole into the model's context or into the handoff state.
- Keep the change documentation text only and consistent with the product.
- Out of scope: changing observation delivery, recall or handoff behaviour or their implementation; requirements the owner did not restate; rewriting recorded decisions, process rules or project instruction texts; any automated check reading documentation; volatile internals beyond the boundary the statement declares; the separate client product; the other scope of this release.
- Changing the product's observation-delivery, recall or handoff behaviour, or any implementation of them; that behaviour is delivered by the other tasks of this release.
- Changing the product itself in any way; the correction is text only.
- Rewriting recorded decisions, process rules or project instruction texts.
- Adding, requiring or accepting any automated check that reads a documentation file.
- Describing internal structure, layout, algorithm steps, page sizes or budgets, timings, runtime bounds, measurements or local environment specifics beyond the behaviour boundary the statement itself declares.
- Rewriting documentation of behaviour this release does not change, except where a passage there states or implies that an observation arrives whole in the context or in the handoff state.
- Requirements of the previous specification the owner did not restate: exit-code reporting, retention of a failed command's output as an artifact, and any other command-output requirement not covered by the shared long-observation requirement.
- Any change to the separate client product.
- The other scope of this release — the daemon interface, removal of the legacy bot, test-progress reporting, watchdog behaviour — which belongs to other tasks.

## Risks

- The behaviour tasks of this release may deliver paging whose details differ from what the text says; any boundary or figure must follow the delivered behaviour or be omitted.
- A partial correction leaves a contradiction: the summary of areas, the closing note or another product document may still say an observation arrives whole in the context or in the handoff state.
- Restating exact page sizes or budgets reintroduces volatile detail that drifts from the product and is itself a documentation defect.
- Because the text is verified by reading it, an inaccurate passage can pass if the reader does not compare it with the delivered behaviour.
- If this task is judged before the behaviour tasks of this release land, the text would describe behaviour that does not exist yet.

## Open Questions

- None.

## Assumptions

- The paginated delivery of long single-step observations, the paginated recall and the bounded handoff state are delivered by the other tasks of this release before this documentation correction is judged; this task changes only the text.
- The product documentation that describes what the agent that works a task is shown is where these statements belong; other product documents are corrected only where they state or imply the contradicting whole-delivery wording.
- The standard pagination mechanism described is the one the product already uses for its other paged contexts — a manifest with full size, page count and how to request any page, the first and the tail page in the prompt, any page read on demand.
- The reader of the change compares the corrected text with the delivered behaviour of the product, since no automated check reads documentation.
- Any figure the statement gives about pages or sizes follows the delivered behaviour or is left out, because a figure the product does not apply is a documentation defect.

## Related Documents

- docs/agent-context.md
- docs/engine-behaviour.md
- README.md
- PLAN.md
- FORGEL.md
- AGENTS.md

## Revision History

- 1.0.0 — initial specification for the documentation-correction task of the current release.
- 1.1.0 — requirements and acceptance grouped into three cohesive work packages of at most four acceptance criteria each; implementation wording removed from requirements, acceptance, constraints, goals, user stories, risks and assumptions.
- 1.2.0 — each work package given a title and description; the change confined to documentation text.
- 1.3.0 — the wording of all fields states that documentation is verified by reading it; the change is confined to documentation text and the product's behaviour is unchanged.
- 2.0.0 — respecified: the owner replaced the task's functional requirements with the shared long-observation requirement (paginated delivery of any single observation of one step, manifest with first and tail page, page requested through an action without re-running the command, paginated recall by character range, bounded handoff state, no endless handoff); requirements, acceptance, scope, goals, stories, risks and assumptions rewritten around only the stated requirements; requirements the owner did not restate (exit-code reporting, retention of a failed command's output as an artifact) removed and listed as non-goals.
- 2.1.0 — the owner's decision that command output is no longer cut at a fixed character count recorded among the decisions that apply to this documentation task; no requirement changed.
- 2.2.0 — requirement and acceptance indices stated as integer positions into the requirement and acceptance lists; every index appears exactly once; each work package covers at most four acceptance criteria.
