# Agent Run: Declare deterministic-outcome and state-isolation rules for end-to-end work

- Task: `20261216115814_declare-deterministic-outcome-and-state-`
- Status: `done`
- Repository: `main`
- Steps: 25
- Finished: 2026-12-16T12:00:03+00:00

## Requirements

- see the task specification below

## Acceptance Criteria

- see the task specification below

## Constraints

- see the task specification below

## Assumptions

- The canonical rules block is the E2E_RULES source in src/forgel/runtime_model.py, rendered by process_model for every role.
- FORGEL.md was not edited because the owner instruction forbids editing it on the agent's own initiative; the written guidance was restated in AGENTS.md and mirrored in docs/prompts.md.
- The quality check role is represented by the existing 'qa' role in the runtime model; no new mechanism or role prompt was added.

## Test Removals

- none

## Context

- Window limit: 1000000 tokens (usable 800000)
- Sessions: 1
- Handoffs: 0
- Model calls: 25
- Estimated input tokens (all calls): 2321216
- Provider input/output tokens: 1842026 / 18094
- Provider cache hit/miss tokens: 1775744 / 66282
- Estimated prompt at the end: 107599 tokens
- State: not needed

## Specification (`docs/program/specs/20261216115814_declare-deterministic-outcome-and-state-.md`)

# Task Spec: Declare deterministic-outcome and state-isolation rules for end-to-end work

## Document Information

| Field | Value |
|-------|-------|
| Feature | Declare deterministic-outcome and state-isolation rules for end-to-end work |
| Project | — |
| Task | `20261216115814_declare-deterministic-outcome-and-state-` |
| Plan | `20261216102138_fix-immediate-forgel-code-and-release-au` |
| Repository | `main` |
| Status | Specification |
| Version | 1.0.0 |
| Created | 2026-12-16T11:58:14+00:00 |
| Source | Plan `20261216102138_fix-immediate-forgel-code-and-release-au` |
| Author | Forgel requirements writer |

## Research

—

## Overview

The end-to-end rules every role receives say what a real end-to-end test is, but nothing about whether a scenario's outcome is reliable or whether one scenario's leftovers can change another's result. The owner sees scenarios that pass and fail intermittently and scenarios that only pass in one execution order. Both obligations — a deterministic verifiable outcome and order-independent state — must be carried by the canonical rules every role receives and must reach everyone who plans, writes requirements, implements, verifies, reviews or audits end-to-end work.

**Outcome:** The canonical end-to-end rules block delivered with every role's instructions states both obligations in binding terms, every planning, requirements, coding, quality-check, review, audit and controlling step receives them intact, the project's own written guidance restates the same two obligations, and the code-owned rules and their delivery to those roles are covered by automated checks.

## Product Intent

End-to-end verification must be trustworthy: a green run must mean the product works, not that the run happened to pass. Scenarios whose outcome cannot be verified reliably are turned into verifiable ones or removed with a stated justification, and state is reset between scenarios or related groups so execution order never decides the result, at a cost proportionate to the goal. The obligation binds plans, specifications, acceptance criteria, implementation, verification, review and release audit alike, and every role that touches end-to-end work must know it.

## User Experience

Owners and agents see the same two obligations wherever end-to-end work is planned, specified, built, checked, reviewed or audited. A scenario that intermittently passes and fails, or that only passes depending on what ran before it, is no longer acceptable work: it is given a criterion that can be verified reliably or removed from the declared set with a stated reason, and scenarios are isolated or grouped so their order cannot change their outcome, without reset costs that outgrow the check.

## Roadmap

—

## Goals

- The end-to-end rules every role receives oblige deterministic, verifiable scenario outcomes, with criterion replacement or justified removal as the remedies.
- The same rules oblige full state reset between scenarios or related groups so execution order cannot change a result, at a proportionate cost.
- Both obligations reach the roles that plan, write requirements, implement, verify, review and audit end-to-end work.
- The project's written guidance states the same two obligations in the same binding terms.
- Automated checks of the code-owned rules and of their delivery fail if either obligation is lost.

## Non-Goals

- Removing or rewriting an existing end-to-end rule, or changing what a real end-to-end test must exercise.
- Removing, restoring or otherwise editing any existing end-to-end scenario as part of this task.
- Changing the declared end-to-end commands or the declared scenario set.
- Adding a mechanism beside the existing canonical rules block.

## User Decisions

| ID | Decision | Source |
|----|----------|--------|
| — | D-019/D-020/D-051/D-071: end-to-end verification is the real user experience on the full product stack in a real interactive session; stubs, fake screens, recorded transcripts and simulated input are never acceptance evidence, and a regression must fail the check. | docs/program/decisions.md — owner messages of 2026-12-02 and later; also recorded as D-112 in FORGEL.md |
| — | D-023: tests that read documentation text are forbidden; correctness of documentation is judged by reading it, not by an automated check. | docs/program/decisions.md — owner: «надо дописать пункт про удаление теста на README т.к. он нарушает текущий процесс» |
| — | Owner's instruction for this release: it is binding on every plan, specification, acceptance criterion, implementation, verification, review and release audit that each end-to-end scenario has a deterministic outcome — the criterion is changed to a verifiable one, and when that is impossible the scenario is removed with a justification — and that state is fully reset between scenarios or related groups so execution order cannot affect the outcome, at a proportionate reset cost. | Owner's release instruction recorded in the product request of this release and restated in the task intent |
| — | Owner's instruction for this release: the two rules are placed in the canonical end-to-end rules block that every role receives, restated in the project instruction documents, and covered by checks of the rules and of the block delivered; they bind the remaining work of the release, including the final end-to-end verification. | Owner's release instruction recorded in the product request of this release and restated in the task intent |

## Functional Requirements

- **FR-1**: Deterministic outcome, rule: the canonical end-to-end rules block every role receives states, as a binding rule, that every scenario exercised end-to-end must have an outcome that is deterministic and can be verified reliably.
- **FR-2**: Deterministic outcome, remedies: the same rule states the remedies in order — when the outcome cannot be verified reliably the criterion is changed to one that can be verified reliably, and when that is not possible the scenario is removed from the declared end-to-end set, with the removal always recorded together with its justification so nothing is dropped silently.
- **FR-3**: Deterministic outcome, binding reach: the rule is stated as binding on every plan, specification, acceptance criterion, implementation, verification, review and release audit, not only on whoever authors scenarios.
- **FR-4**: State isolation, rule: the canonical end-to-end rules block states, as a binding rule, that state must be fully reset between end-to-end scenarios, or between related groups of scenarios, so that the order in which scenarios run cannot affect any outcome.
- **FR-5**: State isolation, proportionate cost: the same rule states that the cost of the reset must stay proportionate to the goal it serves, and that a reset whose cost grows out of proportion to the goal means the approach must change instead of the cost being accepted.
- **FR-6**: State isolation, binding reach: the state-isolation rule is stated as binding on every plan, specification, acceptance criterion, implementation, verification, review and release audit.
- **FR-7**: Delivery to every role: the planner, the requirements writer, the coding agent, the quality check, the reviewer, the release audit and the controlling agent each receive both rules intact in the rules block given with their instructions.
- **FR-8**: Single source: both obligations are carried by the same source that already carries the other end-to-end rules every role receives, so they cannot drift apart from those rules or be restated separately for individual roles.
- **FR-9**: Existing rules preserved: every end-to-end rule already present in the block stays in force with unchanged substance.
- **FR-10**: Written guidance: the project's own written guidance on end-to-end rules says both obligations in binding terms, in the same terms the block every role receives states them.
- **FR-11**: Coverage of the rules: automated checks of the code-owned rules fail when either obligation, or either remedy of the deterministic obligation, is missing from the rules or from the block delivered to roles, and confirm that the block delivered to each named role contains both obligations.

## User Stories

- As the owner I want every end-to-end scenario to have an outcome that is always the same, so that a green run tells me the product works rather than that the run got lucky.
- As the owner I want scenarios isolated from each other's leftovers, so that a scenario does not pass or fail because of what ran before it.
- As a planner, requirements writer, coder, verifier, reviewer, auditor or controlling agent I want these obligations in the rules I am given, so that I apply them without having to remember an instruction from chat.
- As the owner I want a scenario that cannot be verified reliably to be either given a verifiable criterion or removed with a stated reason, so that nothing unreliable stays in the declared set silently.

## Acceptance Criteria

- **AC-1**: Removing the deterministic-outcome rule, or either of its two remedies, from the code-owned end-to-end rules makes the rules checks fail.
- **AC-2**: The delivered block binds the deterministic-outcome rule to plans, specifications, acceptance criteria, implementation, verification, review and release audit, puts changing the criterion to a verifiable one before removal, and requires a recorded justification for every removal.
- **AC-3**: Removing the state-isolation rule, or its proportionality clause, from the code-owned end-to-end rules makes the rules checks fail.
- **AC-4**: The delivered block requires a full reset between scenarios or related groups so execution order cannot affect an outcome, and requires the reset cost to stay proportionate to the goal, with a change of approach when it does not.
- **AC-5**: Delivery is complete: the rules block received by the planner, the requirements writer, the coding agent, the quality check, the reviewer, the release audit and the controlling agent each contains both obligations, as shown by the checks of the delivered block.
- **AC-6**: Existing rules survive delivery: every end-to-end rule that existed before this change is still delivered, with unchanged substance, to those roles, as shown by the checks of the delivered block.
- **AC-7**: The project's own written guidance on end-to-end rules carries both obligations in binding terms, in the same terms the delivered block states them.
- **AC-8**: That written guidance gains no concrete scenario, incident, named provider, tool, credential or environment, and no obligation is weakened or restated there as an optional practice.

## Work Packages

### 1. Deterministic outcome
- Deterministic outcome, rule: the canonical end-to-end rules block every role receives states, as a binding rule, that every scenario exercised end-to-end must have an outcome that is deterministic and can be verified reliably.
- Deterministic outcome, remedies: the same rule states the remedies in order — when the outcome cannot be verified reliably the criterion is changed to one that can be verified reliably, and when that is not possible the scenario is removed from the declared end-to-end set, with the removal always recorded together with its justification so nothing is dropped silently.
- Deterministic outcome, binding reach: the rule is stated as binding on every plan, specification, acceptance criterion, implementation, verification, review and release audit, not only on whoever authors scenarios.
- Removing the deterministic-outcome rule, or either of its two remedies, from the code-owned end-to-end rules makes the rules checks fail.
- The delivered block binds the deterministic-outcome rule to plans, specifications, acceptance criteria, implementation, verification, review and release audit, puts changing the criterion to a verifiable one before removal, and requires a recorded justification for every removal.

### 2. State isolation
- State isolation, rule: the canonical end-to-end rules block states, as a binding rule, that state must be fully reset between end-to-end scenarios, or between related groups of scenarios, so that the order in which scenarios run cannot affect any outcome.
- State isolation, proportionate cost: the same rule states that the cost of the reset must stay proportionate to the goal it serves, and that a reset whose cost grows out of proportion to the goal means the approach must change instead of the cost being accepted.
- State isolation, binding reach: the state-isolation rule is stated as binding on every plan, specification, acceptance criterion, implementation, verification, review and release audit.
- Removing the state-isolation rule, or its proportionality clause, from the code-owned end-to-end rules makes the rules checks fail.
- The delivered block requires a full reset between scenarios or related groups so execution order cannot affect an outcome, and requires the reset cost to stay proportionate to the goal, with a change of approach when it does not.

### 3. Delivery to every role
- Delivery to every role: the planner, the requirements writer, the coding agent, the quality check, the reviewer, the release audit and the controlling agent each receive both rules intact in the rules block given with their instructions.
- Single source: both obligations are carried by the same source that already carries the other end-to-end rules every role receives, so they cannot drift apart from those rules or be restated separately for individual roles.
- Existing rules preserved: every end-to-end rule already present in the block stays in force with unchanged substance.
- Delivery is complete: the rules block received by the planner, the requirements writer, the coding agent, the quality check, the reviewer, the release audit and the controlling agent each contains both obligations, as shown by the checks of the delivered block.
- Existing rules survive delivery: every end-to-end rule that existed before this change is still delivered, with unchanged substance, to those roles, as shown by the checks of the delivered block.

### 4. Written guidance and coverage
- Written guidance: the project's own written guidance on end-to-end rules says both obligations in binding terms, in the same terms the block every role receives states them.
- Coverage of the rules: automated checks of the code-owned rules fail when either obligation, or either remedy of the deterministic obligation, is missing from the rules or from the block delivered to roles, and confirm that the block delivered to each named role contains both obligations.
- The project's own written guidance on end-to-end rules carries both obligations in binding terms, in the same terms the delivered block states them.
- That written guidance gains no concrete scenario, incident, named provider, tool, credential or environment, and no obligation is weakened or restated there as an optional practice.

## End-to-end Scope

—

## Scope Boundaries

- The canonical end-to-end rules block that every role receives with its instructions.
- Delivery of both obligations to the planner, the requirements writer, the coding agent, the quality check, the reviewer, the release audit and the controlling agent.
- The project's own written guidance on end-to-end rules, restated in the same binding terms.
- Automated checks of the code-owned rules and of the block delivered to the named roles.
- Removing or rewriting an existing end-to-end rule, or changing what a real end-to-end test must exercise.
- Removing, restoring or otherwise editing any existing end-to-end scenario as part of this task.
- Changing the declared end-to-end commands or the declared scenario set.
- Adding a mechanism beside the existing canonical rules block.

## Risks

- Writing the obligations as hand-crafted instruction prose would break the project's prompt rules and create a second source of truth beside the canonical block; the obligations must live only in the source that owns the block.
- The removal remedy could be read as a general licence to drop scenarios whose real verification is unavailable; the wording must keep it bound to outcomes that cannot be made reliably verifiable and must require a recorded justification.
- Roles that currently receive an abbreviated rules section may not carry the new obligations; acceptance requires both obligations for the planner, requirements writer, coding agent, quality check, reviewer, release audit and controlling agent, so delivery may need to be completed for them.
- A longer rules block adds to the instructions every role receives; the added text should stay tight so it does not crowd out task context.
- The obligation alone changes no existing scenario, so intermittent scenarios stay intermittent until their own work applies it; this task cannot be mistaken for the removal of the unreliable scenarios.
- If the project's written guidance is edited inconsistently with the delivered block, roles will read two versions of the same obligation; the two must state the same thing in the same terms.

## Open Questions

- None.

## Assumptions

- The canonical block the owner means is the end-to-end rules section delivered with every role's instructions from the runtime's process description; the new obligations join that block and follow its wording style and language.
- "Related groups of scenarios" means a set of scenarios that legitimately share one state and are reset together as one unit; the grouping decision stays with whoever authors the scenario set.
- The named roles are the audience the owner listed; because the block is delivered to every role, no role receives it with the new obligations trimmed away, even though only those roles are explicitly asserted.
- The owner's permission to remove an unreliable scenario with a justification is recorded here as rule text; the actual removal of any scenario from the declared set belongs to other work of this release.
- Existing checks of the process description and of its delivered block are extended rather than replaced.
- The project's written guidance is a plain restatement of the same obligations; no other part of the guidance changes.

## Related Documents

- src/forgel/runtime_model.py
- tests/test_runtime_model.py
- FORGEL.md
- AGENTS.md
- docs/prompts.md

## Revision History

- 1.0.0 — initial specification for declaring the deterministic-outcome and state-isolation end-to-end rules in the canonical rules block, their delivery to every role, their restatement in the project guidance, and their coverage by checks of the rules model.
- 1.1.0 — split into four cohesive work packages, removed every command, path, identifier and runtime step from requirements, acceptance, constraints, goals, user stories, risks and assumptions.
- 1.2.0 — gave every work package its title and restated the implementation-detail constraint in observable terms.
- 1.3.0 — removed the repository-count implementation constraint and restated the rules-block placement constraint in observable terms.
- 1.4.0 — restated the written-guidance obligations purely as observable terms without naming individual documents or implying a check of them.


## Summary

Declared the deterministic-outcome and state-isolation obligations in the canonical end-to-end rules block, extended its binding reach to plans, specifications, acceptance criteria, implementation, verification, review and release audit, and restated both obligations in the project's written guidance. Expanded the runtime model tests to assert both rules and their remedies, their delivery to every named role, and the preservation of every existing end-to-end rule. Ran the updated test module; all 25 tests pass.

## Files Changed

This task's own work only; work another task recorded is not part of it.

- `AGENTS.md`
- `docs/prompts.md`
- `src/forgel/runtime_model.py`
- `tests/test_runtime_model.py`

## Commands

- `["python3", "-m", "unittest", "discover", "-s", "tests", "-p", "test_runtime_model.py"]` → exit 0
- `["python3", "-m", "unittest", "discover", "-s", "tests", "-p", "test_runtime_model.py"]` → exit 0
- `["python3", "-m", "unittest", "discover", "-s", "tests", "-p", "test_runtime_model.py"]` → exit 0

## Final Test Output

```
.........................
----------------------------------------------------------------------
Ran 25 tests in 0.034s

OK

```

## Actions

- search_files: end-to-end|e2e @ src/forgel/runtime_model.py — Locate the canonical end-to-end rules block in the runtime model
- list_files — List test files to find existing checks of the runtime model
- read_file: src/forgel/runtime_model.py — Read the canonical e2e rules block
- read_file: src/forgel/runtime_model.py — Read how the rules block is delivered to roles
- search_files: e2e|end-to-end|E2E_RULES|rules @ tests/test_runtime_model.py — Find existing checks of the e2e rules and delivery
- search_files: End-to-End Verification Rules @ . — Find where end-to-end rules are restated in project guidance
- search_files: E2E_RULES @ . — Find all consumers and tests of E2E_RULES
- read_file: tests/test_runtime_model.py — Read existing runtime model tests
- read_file: AGENTS.md — Read the project written guidance on end-to-end rules
- search_files: End-to-end verification rules|e2e rules|End-to-End @ src/forgel — Check every role prompt for the delivered e2e rules section
- read_file: src/forgel/runtime_model.py — Inspect process_model and role definitions
- search_files: process_model\(|role_context|process_model @ src/forgel — Find how role prompts receive the process model
- read_file: src/forgel/runtime_model.py — Read roles and prompt assembly
- search_files: end-to-end|End-to-End @ docs *.md — Find documented end-to-end guidance
- search_files: E2E|end.to.end @ tests test_*.py — Find existing tests asserting e2e rules delivery
- read_file: docs/prompts.md — Read prompt documentation of the runtime model block
- read_file: tests/test_runtime_model.py — Read remaining runtime model tests
- search_files: skipped end-to-end|never replaced by a stub|real user experience @ src/forgel — Find any abbreviated e2e rules delivery beside the canonical block
- search_files: E2E_RULES|e2e rules|E2E rules @ tests — Find tests that may assert the rules list
- search_files: process_model|runtime model|runtime_model @ src/forgel/task_qa.py — Check whether the QA role receives the process model
- read_file: src/forgel/planner.py — Inspect the planner's abbreviated e2e rules prose
- read_file: src/forgel/specs.py — Inspect the requirements writer's abbreviated e2e rules prose
- read_file: src/forgel/task_review.py — Inspect the reviewer prompt assembly and e2e rules prose
- search_files: process_model|Runtime process and role @ src/forgel — Confirm every named role prompt carries the process model block
- read_file: src/forgel/task_qa.py — Inspect QA prompt construction for the e2e rules block
- search_files: role="qa"|role='qa'|"qa"|qa_prompt|review_prompt\(|task_review @ src/forgel — Find where the quality check role prompt is assembled
- search_files: process_role|SYSTEM_PROMPT|def prompt @ src/forgel/task_review.py — Understand task_review roles and prompt construction
- search_files: prompt|ModelMessage|review_prompt|process_model @ src/forgel/task_qa.py — Check whether QA has its own model prompt
- read_file: src/forgel/task_review.py — Inspect review prompt role parameter and callers
- search_files: End-to-end verification rules \(binding|E2E_RULES|end-to-end verification rules @ . — Check tests or code depending on the rules header or tuple shape
- search_files: assertIn\("End-to-end|skipped end-to-end check is never a pass|several independent user surfaces @ tests — Verify existing assertions on e2e rules delivery
- edit_file: src/forgel/runtime_model.py — Add deterministic-outcome and state-isolation rules to the canonical e2e block
- read_file: src/forgel/runtime_model.py — Read the rendered rules header before editing it
- edit_file: src/forgel/runtime_model.py — Extend the block header to state the full binding reach
- edit_file: AGENTS.md — Restate both obligations in the project written guidance in the same binding terms
- edit_file: docs/prompts.md — Keep prompt documentation in step with the obligations in the rules block
- edit_file: tests/test_runtime_model.py — Declare the obligations and named roles the rules checks must verify
- edit_file: tests/test_runtime_model.py — Add checks for the new rules, their delivery to named roles, and preservation of existing rules
- run: ['python3', '-m', 'unittest', 'discover', '-s', 'tests', '-p', 'test_runtime_model.py'] — Run the updated runtime model tests
- edit_file: tests/test_runtime_model.py — Cover every pre-existing end-to-end rule in the preservation check
- run: ['python3', '-m', 'unittest', 'discover', '-s', 'tests', '-p', 'test_runtime_model.py'] — Re-run updated tests after the added preservation check
- read_file: AGENTS.md — Verify the written guidance wording and formatting
- read_file: docs/prompts.md — Verify the prompt documentation wording
- edit_file: docs/prompts.md — Reflow the edited documentation paragraph to match the file style
- search_files: _review_prompt\(|process_role @ src/forgel — Check which role names reach the process model for quality check
- search_files: role=.?(?:["']qa["']|quality)|quality check|process_model @ src/forgel/task_qa.py — Inspect if the quality check prompt receives the runtime model
- search_files: Model|model|prompt|instruction @ src/forgel/task_qa.py — Determine whether quality check has any model-facing instruction block
- search_files: SYSTEM_PROMPT|E2E rules|end-to-end rule|skipped end-to-end|deterministic @ tests/test_task_review.py — Check reviewer prompt tests for e2e rules expectations
- read_file: tests/test_runtime_model.py — Review the added test constants and methods for correctness and style
