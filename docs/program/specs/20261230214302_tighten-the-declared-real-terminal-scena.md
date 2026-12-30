# Task Spec: Tighten the declared real-terminal scenario to prove the client refuses a task-accept request itself

## Document Information

| Field | Value |
|-------|-------|
| Feature | Tighten the declared real-terminal scenario to prove the client refuses a task-accept request itself |
| Project | — |
| Task | `20261230214302_tighten-the-declared-real-terminal-scena` |
| Plan | `20261230205816_remove-task-acceptance-everywhere-in-the` |
| Repository | `main` |
| Status | Specification |
| Version | 1.0.0 |
| Created | 2026-12-30T21:43:02+00:00 |
| Source | Plan `20261230205816_remove-task-acceptance-everywhere-in-the` |
| Author | Forgel requirements writer |

## Research

—

## Overview

The declared real-terminal proof of a task decision still drives the installed client to carry an owner's acceptance of a task to the engine and judges the screen for a confirmation being recorded. With task acceptance removed from the engine and from the client, that proof asks the product to do something it no longer has, so the declared proof no longer demonstrates the delivered behaviour: on a real terminal, with the real client and the real engine, a request to accept a task must now be observed to be refused by the client itself and to leave no acceptance recorded.

**Outcome:** The declared real-terminal scenario that asks the client to accept a task keeps the name and the place it already has, and now proves the client's own refusal: the owner asks the client to accept a finished task of the current project both in the client's command form and as words typed after a slash at the interactive prompt, and the scenario observes that no suggestion entry is offered for it, the prompt states that none of the commands it offers matches what was typed, the typed text stays in the input window, nothing reaches the engine, and no acceptance is recorded anywhere, while the finished task keeps the same status, finish moment and state history. In the same scenario, at the same prompt, sending that task back for rework with a stated reason still reaches the engine and leaves the task waiting for implementation again with the reason readable. The declared scenario set keeps its names, starts from a fully reset state, fails naming the broken behaviour on any regression, and no other check, test or declared scenario is removed, weakened or skipped.

## Product Intent

The product prepares for a public launch with a clean and truthful surface: task acceptance no longer exists anywhere in the engine or the client, rework stays, and what the product claims through its checks and documentation matches what it actually does. The real-terminal proof is the evidence of the user experience, so it must observe the client refusing the removed request instead of demonstrating a removed behaviour.

## User Experience

A person driving the installed client on a real terminal asks it to accept a finished task the way it was possible before — as the client's command and as words typed after a slash at the prompt. The client offers no command entry for it, the prompt states that nothing it offers matches what was typed, the text stays in the input window and nothing is sent. Nothing changes about the task: it remains as finished as it was and no acceptance of any kind is recorded. Sending the same task back for rework with a stated reason from the same prompt still works, and the task then waits for implementation again with the reason readable as the reason for the return.

## Roadmap

—

## Goals

- The declared real-terminal proof no longer asks the product to carry an acceptance that no longer exists, and instead proves the client's own refusal of that request.
- The refusal is proven where the owner experiences it: on a real terminal, in the client's command form and in the slash form at the interactive prompt.
- No acceptance is recorded anywhere after the attempts, and the finished task stays exactly as finished as it was.
- Sending work back for rework from the same prompt still reaches the engine and leaves the task as described.
- The declared scenario set and all other checks, unit and end-to-end, stay intact and green, and the description of the scenarios matches the delivered behaviour.

## Non-Goals

- Changing the client itself; the client's own removal of its accept command is delivered separately and is not part of this task
- Removing task acceptance in the engine, its legacy machinery, or acceptance data already held by existing projects (no migration and no compatibility window)
- Removing deploy or cleaning the engine's command layer
- Adding any acceptance command, acceptance action, acceptance record or compatibility handling
- Adding, removing, renaming or skipping any declared end-to-end scenario or declared check
- Changing release approval and rejection gates, reconciliation decisions, file-proposal decisions or the meaning of acceptance criteria
- Any web interface, new provider or new messaging channel

## User Decisions

| ID | Decision | Source |
|----|----------|--------|
| — | D-163: The proposed Forgel Code command set is approved, including rework and excluding task acceptance. | Owner request, Decisions section |
| — | D-164: Remove task acceptance everywhere; keep rework. | Owner request, Decisions section and section 4.1 |
| — | D-165: Remove legacy acceptance support completely, with no compatibility window; old acceptance state is not migrated. | Owner request, Decisions section and section 4.1 |
| — | D-019, D-020, D-051, D-071: Real-terminal end-to-end verification is mandatory, exercises the real client's terminal handling, and never accepts stubs, fake screens, recorded transcripts or simulated input as evidence. | Owner messages on real-terminal verification |
| — | D-122, D-142: Every end-to-end scenario has a deterministic, reliably verifiable outcome, and state is fully reset between scenarios or groups with a reset cost proportionate to the goal. | Owner message introducing the binding end-to-end rules |
| — | D-023, D-123, D-143: Automated tests that read documentation files are forbidden; documentation correctness is established by reading the text. | Owner messages on the rule prohibiting documentation tests |

## Functional Requirements

- **FR-1**: Work package 1 (requirements 0, 1, 2). R0: The declared real-terminal scenario that asks the client to accept a task keeps the name and the place it already has in the declared scenario set of the real-terminal end-to-end run; the declared scenario set of every declared end-to-end run keeps the same names, with nothing added, renamed, removed or skipped, so existing checks that pin that set stay valid. R1: The scenario begins from a fully reset state — the project's fixtures are restored and the terminal session is opened fresh for it — so it gives the same outcome when run alone and when the whole declared real-terminal set runs in any order. R2: Every observation of the scenario is decided from what the real terminal shows and from the engine's own recorded state, produced by the real installed client and the real engine; no stub, fake screen, recorded transcript or simulated input stands in for them.
- **FR-2**: Work package 2 (requirements 3, 4, 5, 6, 7). R3: In the scenario the owner asks the client to accept a finished task of the current project in both ways open to the owner: as the client's own command and as words typed after a slash at the interactive prompt. R4: For the request typed after a slash no suggestion entry is offered for it, the prompt states in plain words that none of the commands it offers matches what was typed, pressing Enter sends nothing, and the typed text stays in the input window. R5: For either way of asking, nothing reaches the engine: the engine performs no operation for the request and takes no acceptance decision. R6: No acceptance is recorded anywhere: after both attempts the engine's own task state shows the finished task with the same status, the same finish moment and the same state history as before, and holds no acceptance record of any kind. R7: When an observation of this package does not hold, the scenario's check fails and its explanation names the broken behaviour, saying which observation failed and what the terminal and the task state showed.
- **FR-3**: Work package 3 (requirements 8, 9, 10). R8: In the same scenario, at the same prompt and after the refusal, the owner sends the same finished task back to work with a stated reason, and that request reaches the engine. R9: The engine's own task state then shows the task waiting for implementation again, with the stated reason readable as the reason for the return. R10: When the rework request does not reach the engine or does not leave the task as described, the scenario's check fails and its explanation names the broken behaviour.
- **FR-4**: Work package 4 (requirements 11, 12, 13, 14). R11: No other declared real-terminal scenario and no other declared end-to-end check is removed, renamed, skipped or weakened to make the tightened scenario pass; each keeps its observations. R12: The repository's unit checks are brought into line with the tightened scenario: checks that described the earlier outcome of a carried acceptance — a confirmation recorded on the task — are replaced by checks of the new observable behaviour, checks that pin the declared scenario set stay valid, and the unit suite passes with nothing deleted or weakened. R13: The engine's removal of task acceptance stands unchanged: this task adds no acceptance command, no acceptance action, no acceptance record and no handling of old acceptance state, and adds no rework behaviour that does not already exist. R14: The current description of the real-terminal task-decision scenarios in the repository's end-to-end documentation states the new behaviour — that the client refuses the request to accept a task itself and records no acceptance — and no longer describes the client carrying an acceptance to the engine; that text is judged by reading it.

## User Stories

- As the owner, I want the real-terminal proof to show the client refusing a request to accept a task, so that the evidence of my product matches the product I actually have.
- As the owner, I want the refusal to be visible at the prompt and to leave my typed text in place, so that I am not left wondering whether something was sent.
- As the owner, I want sending work back for rework to keep working from the same prompt, so that the decision I kept stays usable.
- As a maintainer, I want the declared scenario to keep its name and the declared set to keep its names, so that nothing disappears from the declared proof and no existing check is disturbed.

## Acceptance Criteria

- **AC-1**: Work package 1 (criteria 0, 1, 2). AC0: The scenario keeps its declared name and the declared scenario set of the real-terminal end-to-end run is unchanged, and the checks that pin that set still pass. Check: repository test gate. AC1: The named scenario succeeds when run alone and when the whole declared real-terminal set runs, and its outcome does not depend on the order of the scenarios. Check: declared end-to-end gate. AC2: Every observation of the scenario is read from the real terminal's screen and from the engine's own recorded state, with the real installed client and the real engine. Check: review.
- **AC-2**: Work package 2 (criteria 3, 4, 5). AC3: On a real terminal the scenario shows that asking the client to accept a finished task — as its own command and as words typed after a slash — offers no suggestion entry, states at the prompt that no offered command matches what was typed, leaves the typed text in the input window and sends nothing to the engine. Check: declared end-to-end gate. AC4: After both attempts the engine's own task state still shows the finished task with the same status, finish moment and state history, and no acceptance record exists anywhere. Check: declared end-to-end gate. AC5: A regression that lets the accept request reach the engine or that records an acceptance makes the scenario fail with an explanation naming the broken behaviour. Check: declared end-to-end gate, whose failure evidence names the failed observation.
- **AC-3**: Work package 3 (criteria 6, 7). AC6: In the same scenario, sending the same finished task back for rework with a stated reason from the same prompt reaches the engine and leaves the task waiting for implementation again with that reason readable. Check: declared end-to-end gate. AC7: A regression in the rework path makes the scenario fail with an explanation naming what was expected and what the terminal and the task state showed. Check: declared end-to-end gate.
- **AC-4**: Work package 4 (criteria 8, 9, 10). AC8: Every other declared real-terminal scenario and every other declared end-to-end check keeps its observations and still passes. Check: repository test gate. AC9: The repository's unit suite passes, with the checks that described the earlier acceptance outcome replaced by checks of the new observable behaviour and with no check deleted or weakened. Check: repository test gate. AC10: No acceptance command, action, record or compatibility handling is introduced anywhere. Check: review. AC11: The end-to-end documentation describes the client's own refusal and no longer describes the client carrying an acceptance to the engine. Check: review.

## Work Packages

### 1. All requirements
- Work package 1 (requirements 0, 1, 2). R0: The declared real-terminal scenario that asks the client to accept a task keeps the name and the place it already has in the declared scenario set of the real-terminal end-to-end run; the declared scenario set of every declared end-to-end run keeps the same names, with nothing added, renamed, removed or skipped, so existing checks that pin that set stay valid. R1: The scenario begins from a fully reset state — the project's fixtures are restored and the terminal session is opened fresh for it — so it gives the same outcome when run alone and when the whole declared real-terminal set runs in any order. R2: Every observation of the scenario is decided from what the real terminal shows and from the engine's own recorded state, produced by the real installed client and the real engine; no stub, fake screen, recorded transcript or simulated input stands in for them.
- Work package 2 (requirements 3, 4, 5, 6, 7). R3: In the scenario the owner asks the client to accept a finished task of the current project in both ways open to the owner: as the client's own command and as words typed after a slash at the interactive prompt. R4: For the request typed after a slash no suggestion entry is offered for it, the prompt states in plain words that none of the commands it offers matches what was typed, pressing Enter sends nothing, and the typed text stays in the input window. R5: For either way of asking, nothing reaches the engine: the engine performs no operation for the request and takes no acceptance decision. R6: No acceptance is recorded anywhere: after both attempts the engine's own task state shows the finished task with the same status, the same finish moment and the same state history as before, and holds no acceptance record of any kind. R7: When an observation of this package does not hold, the scenario's check fails and its explanation names the broken behaviour, saying which observation failed and what the terminal and the task state showed.
- Work package 3 (requirements 8, 9, 10). R8: In the same scenario, at the same prompt and after the refusal, the owner sends the same finished task back to work with a stated reason, and that request reaches the engine. R9: The engine's own task state then shows the task waiting for implementation again, with the stated reason readable as the reason for the return. R10: When the rework request does not reach the engine or does not leave the task as described, the scenario's check fails and its explanation names the broken behaviour.
- Work package 4 (requirements 11, 12, 13, 14). R11: No other declared real-terminal scenario and no other declared end-to-end check is removed, renamed, skipped or weakened to make the tightened scenario pass; each keeps its observations. R12: The repository's unit checks are brought into line with the tightened scenario: checks that described the earlier outcome of a carried acceptance — a confirmation recorded on the task — are replaced by checks of the new observable behaviour, checks that pin the declared scenario set stay valid, and the unit suite passes with nothing deleted or weakened. R13: The engine's removal of task acceptance stands unchanged: this task adds no acceptance command, no acceptance action, no acceptance record and no handling of old acceptance state, and adds no rework behaviour that does not already exist. R14: The current description of the real-terminal task-decision scenarios in the repository's end-to-end documentation states the new behaviour — that the client refuses the request to accept a task itself and records no acceptance — and no longer describes the client carrying an acceptance to the engine; that text is judged by reading it.
- Work package 1 (criteria 0, 1, 2). AC0: The scenario keeps its declared name and the declared scenario set of the real-terminal end-to-end run is unchanged, and the checks that pin that set still pass. Check: repository test gate. AC1: The named scenario succeeds when run alone and when the whole declared real-terminal set runs, and its outcome does not depend on the order of the scenarios. Check: declared end-to-end gate. AC2: Every observation of the scenario is read from the real terminal's screen and from the engine's own recorded state, with the real installed client and the real engine. Check: review.
- Work package 2 (criteria 3, 4, 5). AC3: On a real terminal the scenario shows that asking the client to accept a finished task — as its own command and as words typed after a slash — offers no suggestion entry, states at the prompt that no offered command matches what was typed, leaves the typed text in the input window and sends nothing to the engine. Check: declared end-to-end gate. AC4: After both attempts the engine's own task state still shows the finished task with the same status, finish moment and state history, and no acceptance record exists anywhere. Check: declared end-to-end gate. AC5: A regression that lets the accept request reach the engine or that records an acceptance makes the scenario fail with an explanation naming the broken behaviour. Check: declared end-to-end gate, whose failure evidence names the failed observation.
- Work package 3 (criteria 6, 7). AC6: In the same scenario, sending the same finished task back for rework with a stated reason from the same prompt reaches the engine and leaves the task waiting for implementation again with that reason readable. Check: declared end-to-end gate. AC7: A regression in the rework path makes the scenario fail with an explanation naming what was expected and what the terminal and the task state showed. Check: declared end-to-end gate.
- Work package 4 (criteria 8, 9, 10). AC8: Every other declared real-terminal scenario and every other declared end-to-end check keeps its observations and still passes. Check: repository test gate. AC9: The repository's unit suite passes, with the checks that described the earlier acceptance outcome replaced by checks of the new observable behaviour and with no check deleted or weakened. Check: repository test gate. AC10: No acceptance command, action, record or compatibility handling is introduced anywhere. Check: review. AC11: The end-to-end documentation describes the client's own refusal and no longer describes the client carrying an acceptance to the engine. Check: review.

## End-to-end Scope

—

## Scope Boundaries

- The declared real-terminal scenario that asks the client to accept a task, re-pointed in place to the client's own refusal and to the unchanged rework path
- The observations of that scenario, its start from a fully reset state, and its failure evidence naming the broken behaviour
- The repository's unit checks that describe that scenario's outcome, brought into line with the new observable behaviour
- The repository's current description of the real-terminal task-decision scenarios, brought into line with the delivered behaviour
- Changing the client itself; the client's own removal of its accept command is delivered separately and is not part of this task
- Removing task acceptance in the engine, its legacy machinery, or acceptance data already held by existing projects (no migration and no compatibility window)
- Removing deploy or cleaning the engine's command layer
- Adding any acceptance command, acceptance action, acceptance record or compatibility handling
- Adding, removing, renaming or skipping any declared end-to-end scenario or declared check
- Changing release approval and rejection gates, reconciliation decisions, file-proposal decisions or the meaning of acceptance criteria
- Any web interface, new provider or new messaging channel

## Risks

- The scenario can only pass once the client stops offering acceptance and states at the prompt that no offered command matches the typed text; if that change is late or worded differently, the scenario fails on the client rather than on this side.
- The earlier scenario relies on shared reading helpers that other unit checks also use; replacing them carelessly would break the suite or silently drop coverage.
- Proving that nothing reaches the engine depends on comparing the engine's activity immediately before and after each attempt; a careless comparison could pass without proving anything.
- Proving the rework path at the prompt depends on the run's answers being fixed; an unstable run would make the scenario flaky and break the determinism rule.
- Leftover acceptance data in reused fixtures could make the observation that no acceptance is recorded ambiguous; the scenario must start from a fully reset state.
- The wording of the refusal belongs to the client; asserting an exact sentence would break on harmless wording changes, so the observation stays on the meaning the prompt states.

## Open Questions

- None.

## Assumptions

- The engine-side removal of task acceptance is already in place from the earlier task of this line of work, so the engine offers no acceptance operation for the scenario to exercise.
- The client's own removal of its accept command, and its plain statement at the prompt that no offered command matches the typed text, are delivered by the client alongside this change; the scenario observes that behaviour as it will then be, and nothing in this task asks the engine's side to change the client.
- The request to accept is asked in two ways — the client's own command form and words typed after a slash at the interactive prompt — and both are covered by the same declared scenario.
- Sending work back for rework uses the ways the owner already has at the prompt, with no new client capability introduced by this task; the scenario proves the outcome in the engine's own task state.
- The answers the run receives from the model are fixed for the scenario, so the rework request produces the same task state on every run.
- The tightened scenario is expected to fail until the client change is in place; that ordering is intended, not a defect of this task.

## Related Documents

- FORGEL.md
- AGENTS.md
- tests/e2e/README.md
- docs/program/decisions.md

## Revision History

- 1.0.0 — first specification of this task: the declared real-terminal scenario that asks the client to accept a task is re-pointed in place to the client's own refusal and to the unchanged rework path.
- 1.1.0 — work packages carry integer indices, the documentation criterion is isolated as a review-only check, and implementation details are removed from requirements, acceptance, constraints, goals, user stories, risks and assumptions.
