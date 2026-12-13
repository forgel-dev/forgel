# Task Spec: Review the delivered unbounded agent context and file writes

## Document Information

| Field | Value |
|-------|-------|
| Feature | Review the delivered unbounded agent context and file writes |
| Project | — |
| Task | `20261212203809_review-the-delivered-unbounded-agent-con` |
| Plan | `` |
| Repository | `main` |
| Status | Specification |
| Version | 1.0.0 |
| Created | 2026-12-13T00:28:18+00:00 |
| Source | Plan `` |
| Author | Forgel requirements writer |

## Research

—

## Overview

What an agent is shown — its instructions, its conversation history, the file content it reads and the command output it observes — and what it may write are not the product's declared behaviour: an agent can receive a shortened view that looks complete, and a file write can be refused at a size the product never declared as limited.

**Outcome:** The delivered behaviour for agent instructions, conversation history, file reads, command output and file writes is stated as the product's behaviour and matches what agents actually experience: no agent is given a silently partial view, no agent is refused a write inside the stated accepted size, and the repository's existing test gate passes with that behaviour in force.

## Product Intent

An agent works from a complete, honestly declared picture of its context and can write within the product's stated limits; the harness never quietly hides part of the picture or blocks a write the product does not limit.

## User Experience

The owner's agents behave predictably: when the engine shortens what an agent sees, the agent knows the view is partial and acts accordingly, and a write inside the stated limit is not lost to an undeclared refusal.

## Roadmap

—

## Goals

- The behaviour for what an agent is shown and what it may write is declared and true.
- No agent receives a silently shortened view of its instructions, history, file reads or command output.
- No agent is refused a file write inside the stated accepted size.
- The repository's existing test gate passes with that behaviour in force.

## Non-Goals

- Introducing a new context or size limit, or removing an existing one, beyond what making the behaviour declared and non-silent requires.
- Adding conversation compaction, summarisation or a new conversation model.
- Changing the Forgel Code client, its screen or its terminal behaviour.
- Changing how releases are audited, versioned or published.
- Reworking unrelated escalated pending changes.

## User Decisions

| ID | Decision | Source |
|----|----------|--------|
| — | The client is a thin UI over the engine's commands; model access, the sandbox, independent QA, review and release approval stay in the engine, so what an agent sees and may write is engine behaviour. | D-002 |
| — | The engine itself may be changed in this line of work when that is required to deliver the agreed behaviour. | D-017, D-022, D-026 |
| — | Tests that read documentation text are forbidden; correctness of documentation is judged by reading it. | D-023, D-106 |
| — | Documentation states behaviour and contracts and never volatile implementation detail; a divergence is fixed by removing the detail, not by changing delivered behaviour or tuning a limit. Requirements documents state functional requirements only. | D-109, D-110 |
| — | Review is the last stage: a task whose independent review passes is done. | D-120 |
| — | Unit tests belong to each repository's own gate; the environment contract declares build, setup and end-to-end gates only. | D-125 |
| — | Real-terminal end-to-end verification stays mandatory for client-facing behaviour and must fail on regression; this task changes no client surface. | D-019, D-020, D-051 |

## Functional Requirements

- **FR-1**: [Declared behaviour] The product states, as its own behaviour, for each of the five areas — the instructions an agent receives, its conversation history, the file content it reads, the command output it observes and its file writes — whether that area is bounded and, where it is bounded, what an agent experiences when the boundary is reached.
- **FR-2**: [Declared behaviour] The stated behaviour covers file writes as a size an agent's write may reach and what an agent experiences at a size the product does not accept.
- **FR-3**: [Declared behaviour] Every limit the product states is one the engine applies, and every limit the engine applies in these five areas is stated; no area is left unstated and no limit is left unstated.
- **FR-4**: [No silently shortened view] An agent is never silently given a shortened view of its instructions, its conversation history, a file it reads or command output: where the engine shortens any of them, the agent is told in the same turn that the view is partial.
- **FR-5**: [No silently shortened view] An agent's file write is accepted at and below the stated accepted size and is never refused for a size inside that stated limit; a write beyond it fails in the declared way rather than silently.
- **FR-6**: [No silently shortened view] The behaviour is deterministic: the same input gives an agent the same view and the same write outcome on repeated runs, independent of incidental state.
- **FR-7**: [Proof in force] The repository's existing test gate passes with the declared view and write behaviour in force, without removing, skipping or weakening any existing test.
- **FR-8**: [Proof in force] The product's statement and the engine's delivered behaviour agree for all five areas; a stated detail that does not match the delivered behaviour is corrected by fixing the statement, never by altering the delivered behaviour to fit the text.

## User Stories

- As the owner, I want the limits on what an agent sees and writes stated, so that I can reason about agent behaviour without reading the product's internals.
- As an agent, I want a shortened view marked as partial so that I do not act on a picture that looks complete but is not.
- As an agent, I want a write inside the stated limit to succeed so that I do not lose work to an undeclared refusal.
- As a reviewer, I want the statement and the delivered behaviour to agree so that the declaration stays trustworthy.

## Acceptance Criteria

- **AC-1**: [Declared behaviour] A reviewer reading the product's statement can tell, for each of the five areas — instructions, conversation history, file reads, command output and file writes — whether it is bounded and what an agent experiences at the boundary. Judged by review.
- **AC-2**: [Declared behaviour] Every limit the statement gives is one the engine applies, and every limit the engine applies in these five areas is stated. Judged by review.
- **AC-3**: [No silently shortened view] When the engine shortens an agent's instructions, history, a file read or command output, the agent is told in the same turn that the view is partial. Judged by the repository test gate.
- **AC-4**: [No silently shortened view] The same input gives the agent the same view on repeated runs. Judged by the repository test gate.
- **AC-5**: [No silently shortened view] A file write inside the stated accepted size succeeds and a write beyond it fails in the declared way. Judged by the repository test gate.
- **AC-6**: [Proof in force] The repository's existing test gate passes with the behaviour in force, and no pre-existing test was removed, skipped or weakened. Judged by the repository test gate and review.
- **AC-7**: [Proof in force] The product's statement and the engine's delivered behaviour agree for all five areas, and any disagreeing detail is corrected in the statement. Judged by review.

## Work Packages

### 1. Declared behaviour for what an agent sees and writes
- [Declared behaviour] The product states, as its own behaviour, for each of the five areas — the instructions an agent receives, its conversation history, the file content it reads, the command output it observes and its file writes — whether that area is bounded and, where it is bounded, what an agent experiences when the boundary is reached.
- [Declared behaviour] The stated behaviour covers file writes as a size an agent's write may reach and what an agent experiences at a size the product does not accept.
- [Declared behaviour] Every limit the product states is one the engine applies, and every limit the engine applies in these five areas is stated; no area is left unstated and no limit is left unstated.
- [Declared behaviour] A reviewer reading the product's statement can tell, for each of the five areas — instructions, conversation history, file reads, command output and file writes — whether it is bounded and what an agent experiences at the boundary. Judged by review.
- [Declared behaviour] Every limit the statement gives is one the engine applies, and every limit the engine applies in these five areas is stated. Judged by review.

### 2. No silently shortened view of what an agent sees
- [No silently shortened view] An agent is never silently given a shortened view of its instructions, its conversation history, a file it reads or command output: where the engine shortens any of them, the agent is told in the same turn that the view is partial.
- [No silently shortened view] The behaviour is deterministic: the same input gives an agent the same view and the same write outcome on repeated runs, independent of incidental state.
- [No silently shortened view] When the engine shortens an agent's instructions, history, a file read or command output, the agent is told in the same turn that the view is partial. Judged by the repository test gate.
- [No silently shortened view] The same input gives the agent the same view on repeated runs. Judged by the repository test gate.

### 3. Writes accepted inside the stated size
- [No silently shortened view] An agent's file write is accepted at and below the stated accepted size and is never refused for a size inside that stated limit; a write beyond it fails in the declared way rather than silently.
- [No silently shortened view] A file write inside the stated accepted size succeeds and a write beyond it fails in the declared way. Judged by the repository test gate.

### 4. Behaviour proven in force and consistent with the statement
- [Proof in force] The repository's existing test gate passes with the declared view and write behaviour in force, without removing, skipping or weakening any existing test.
- [Proof in force] The product's statement and the engine's delivered behaviour agree for all five areas; a stated detail that does not match the delivered behaviour is corrected by fixing the statement, never by altering the delivered behaviour to fit the text.
- [Proof in force] The repository's existing test gate passes with the behaviour in force, and no pre-existing test was removed, skipped or weakened. Judged by the repository test gate and review.
- [Proof in force] The product's statement and the engine's delivered behaviour agree for all five areas, and any disagreeing detail is corrected in the statement. Judged by review.

## End-to-end Scope

—

## Scope Boundaries

- Declare, as the product's behaviour, whether each of the five areas — the instructions an agent receives, its conversation history, the file content it reads, the command output it observes and its file writes — is bounded, and what an agent experiences at a boundary.
- Make any shortening of those views explicit to the agent instead of silent.
- Make a file write inside the stated accepted size succeed and a write beyond it fail in the declared way.
- Keep the product's statement and the engine's delivered behaviour consistent across all five areas.
- Keep the repository's existing test gate green with the behaviour in force.
- Introducing a new context or size limit, or removing an existing one, beyond what making the behaviour declared and non-silent requires.
- Adding conversation compaction, summarisation or a new conversation model.
- Changing the Forgel Code client, its screen or its terminal behaviour.
- Changing how releases are audited, versioned or published.
- Reworking unrelated escalated pending changes.

## Risks

- If the engine shortens a view silently today, telling the agent is a behaviour change and a reviewer may read it as scope growth.
- Where the delivered behaviour and a written limit disagree, the wrong one has to be identified; altering the delivered behaviour to fit the text is forbidden and would fail review.
- The proof is the repository's own test gate; a regression in an agent's view reached by an input the gate does not cover would still change what an agent experiences without being caught.
- The task can be read as statement-only and passed by a declaration that does not match what agents experience; review plus the test gate must jointly prevent that.
- If the engine already gives agents complete views in every area, the task collapses to declaring and proving completeness, and a reviewer may judge that as not delivering the behaviour the audit reported.
- An unclear boundary between a shortened view and an unrelated failure could leave the agent unable to tell partial content from an error.

## Open Questions

- None.

## Assumptions

- The engine already bounds at least one of the five areas; the task states the delivered behaviour rather than inventing a bound or removing one the product intends to keep.
- Where a view is bounded, telling the agent that the view is partial is the accepted resolution; removing a bound is chosen only where the product already intends the view to be complete.
- The recorded acceptance limits proof to the repository's own test gate, so no client terminal scenario belongs to this task.
- The five areas in scope are exactly the instructions an agent receives, its conversation history, the file content it reads, the command output it observes and its file writes; no further area is added.
- The audit's finding of a silently shortened view is closed by making the shortening explicit to the agent, which counts as delivering the missing behaviour rather than documenting an absence.
- Telling the agent that a view is partial is a behaviour change visible to the agent, not a cosmetic wording change.

## Related Documents

- FORGEL.md
- AGENTS.md
- docs/engine-behaviour.md
- docs/engine-behaviour-audit.md
- docs/prompts.md

## Revision History

- 1.0.0 — Initial specification: declared behaviour for agent instructions, conversation history, file reads, command output and file writes; no silently shortened view; writes accepted inside the stated size; the repository test gate in force.
- 1.1.0 — Grouped requirements and acceptance into four cohesive work packages with integer indices; removed implementation wording from requirements, acceptance, constraints, goals, user stories, risks and assumptions.
- 1.2.0 — Every work package carries a title; removed a forbidden automated check requirement; statement correctness judged by review only; a disagreeing detail is corrected in the statement, never by reshaping delivered behaviour.
