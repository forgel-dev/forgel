# Agent Run: Star the binding end-to-end rules in the native context instructions

- Task: `20261217141803_star-the-binding-end-to-end-rules-in-the`
- Status: `done`
- Repository: `main`
- Steps: 6
- Finished: 2026-12-17T14:57:59+00:00

## Requirements

- see the task specification below

## Acceptance Criteria

- see the task specification below

## Constraints

- see the task specification below

## Assumptions

- The native context instruction document read before any other project instruction is the project-level FORGEL.md, which declares itself first in the read order.
- The owner's instruction recorded for this release is sufficient authority to edit FORGEL.md despite the standing rule that it changes only on direct owner instruction.
- The two obligations were added as separate bold bullets beside the existing end-to-end rule to give them the same standing without altering the existing rule's text or meaning.
- The wording mirrors the canonical end-to-end rule block in src/forgel/runtime_model.py so both state the same condition, remedy and bound set.

## Test Removals

- none

## Context

- Window limit: 1000000 tokens (usable 800000)
- Sessions: 1
- Handoffs: 0
- Model calls: 6
- Estimated input tokens (all calls): 228313
- Provider input/output tokens: 169498 / 2229
- Provider cache hit/miss tokens: 151296 / 18202
- Estimated prompt at the end: 41393 tokens
- State: not needed

## Specification (`docs/program/specs/20261217141803_star-the-binding-end-to-end-rules-in-the.md`)

# Task Spec: Star the binding end-to-end rules in the native context instructions

## Document Information

| Field | Value |
|-------|-------|
| Feature | Star the binding end-to-end rules in the native context instructions |
| Project | — |
| Task | `20261217141803_star-the-binding-end-to-end-rules-in-the` |
| Plan | `` |
| Repository | `main` |
| Status | Specification |
| Version | 1.0.0 |
| Created | 2026-12-17T14:57:44+00:00 |
| Source | Plan `` |
| Author | Forgel requirements writer |

## Research

—

## Overview

The two binding end-to-end obligations — every end-to-end scenario needs a deterministic, reliably verifiable outcome, and state must be fully reset between scenarios or related groups at a proportionate cost — are carried by the canonical end-to-end rule block and by the secondary instruction documents, but not by the native context instruction document that every role reads before any other. A role that consults only that first document can treat scenario outcomes as reliably verifiable and scenario order as irrelevant, and finds there no stated remedy and no stated set of bound roles.

**Outcome:** The project's native context instruction document that every role reads before any other states both obligations as binding rules, together with their remedies and the roles, stages and gates they bind, in the same terms as the other end-to-end rules it already carries; the end-to-end rules already present there stay in force unchanged in meaning; correctness of the documentation is established by reading the text and no automated check of documentation is added; and the change alters documentation only.

## Product Intent

End-to-end rules are binding on every plan, specification, acceptance criterion, implementation, verification, review and release audit, and every role must meet them from the instruction document it reads first, so that scenario outcomes are deterministic and reliable and scenario order never affects a result, at a proportionate cost.

## User Experience

An owner or a role that opens the native context instruction document finds the two end-to-end obligations stated as binding rules beside the end-to-end obligations already there, sees what to do when a scenario's outcome cannot be verified reliably and when a reset becomes disproportionate, and sees which plans, specifications, acceptance criteria, implementations, verifications, reviews and release audits they bind.

## Roadmap

—

## Goals

- Every role that reads the native context instruction document first meets the two binding end-to-end obligations.
- The remedies for both obligations are stated beside them.
- The roles, stages and gates bound by the obligations are named.
- The obligations agree with the canonical end-to-end rule block every role receives.
- No end-to-end rule already in force is weakened, removed or contradicted.

## Non-Goals

- Changing product behaviour, runtime stages, stage ownership, gates or release policy.
- Changing any other instruction or documentation document.
- Adding, requiring or accepting an automated check that reads documentation text.
- Restating existing end-to-end rules in weaker or conflicting terms.

## User Decisions

| ID | Decision | Source |
|----|----------|--------|
| — | Tests, guards and automated checks that read documentation text are forbidden; correctness of documentation is judged by reading it. | D-023, docs/program/decisions.md |
| — | Real-terminal end-to-end verification is mandatory, does not accept stubs or simulated input as evidence, and must fail on a regression. | D-019, D-020, D-051, D-071, docs/program/decisions.md |
| — | The owner instructed that the two binding end-to-end rules — deterministic reliably verifiable outcome with the criterion changed or the scenario removed with a recorded justification, and full state reset between scenarios or related groups at a proportionate cost — be reflected in the native context instruction document, the secondary instructions and the prompt documentation, and bind every plan, specification, acceptance criterion, implementation, QA, review and release audit. | Owner's message recorded in the release request for this release, items 2 and 3 |

## Functional Requirements

- **FR-1**: R1: The native context instruction document that every role reads before any other project instruction requires that every end-to-end scenario have an outcome that is deterministic and can be verified reliably.
- **FR-2**: R2: That document states both remedies for an outcome that cannot be verified reliably: the criterion is changed to one that can be verified reliably, and where that is not possible the scenario is removed from the declared end-to-end set, with the removal always recorded together with its justification so nothing is dropped silently.
- **FR-3**: R3: That document requires that state is fully reset between end-to-end scenarios, or between related groups of scenarios, so that the order in which scenarios run cannot affect any outcome.
- **FR-4**: R4: That document states that when the cost of a reset grows out of proportion to the goal it serves, the approach must change instead of the cost being accepted.
- **FR-5**: R5: The two obligations are presented there as binding rules, of the same terms and standing as the other end-to-end rules that document already carries, not as advice, recommendation or guidance.
- **FR-6**: R6: The document names the roles, stages and gates the obligations bind: every plan, specification, acceptance criterion, implementation, verification, review and release audit.
- **FR-7**: R7: The end-to-end rules already present in that document remain in force and unchanged in meaning — the real user experience on the full product stack; no stub, fake screen, recorded transcript, simulated input or bypass of the product's own interface as evidence; separate verification of each independent user surface with the configuration that applies to it; and a missing capability blocking the work rather than the check being skipped.
- **FR-8**: R8: The two obligations as stated in that document do not contradict the canonical end-to-end rule block every role receives, and state no differing condition, remedy or bound set.
- **FR-9**: R9: The statement stays general: it carries no concrete scenario, incident, failure example, named provider, tool, credential or environment.
- **FR-10**: R10: The added text is written in English, the artifact language of the project.

## User Stories

- As a role that reads the native context instruction document before any other project instruction, I want the two binding end-to-end obligations stated there with their remedies and the roles they bind, so that I apply them in planning, requirement writing, implementation, verification and review without consulting another document first.

## Acceptance Criteria

- **AC-1**: A1: Reading the document confirms that both obligations are present and stated as binding rules of the same standing as the end-to-end rules it already carries.
- **AC-2**: A2: Reading the text confirms that both remedies for an outcome that cannot be verified reliably are stated: the criterion is changed to a reliably verifiable one, and failing that the scenario is removed with a recorded justification.
- **AC-3**: A3: Reading the text confirms that the reset obligation covers scenarios and related groups of scenarios, makes scenario order unable to affect any outcome, and requires a change of approach when the reset cost becomes disproportionate.
- **AC-4**: A4: Reading the text confirms that the bound set is named: every plan, specification, acceptance criterion, implementation, verification, review and release audit.
- **AC-5**: A5: Reading the document confirms that the end-to-end rules present before the change are still in force, and that none was removed, softened or contradicted.
- **AC-6**: A6: Comparing the two obligations in the document with the canonical end-to-end rule block every role receives confirms agreement in condition, remedy and bound set, with no contradiction.
- **AC-7**: A7: Reading the added text confirms that it is in English and carries no concrete scenario, incident, failure example, named provider, tool, credential or environment.
- **AC-8**: A8: Reviewing the change confirms that correctness of the documentation was established by reading the text and that no automated check of documentation text was added.

## Work Packages

### 1. Both obligations and their remedies in the first-read instruction document
- R1: The native context instruction document that every role reads before any other project instruction requires that every end-to-end scenario have an outcome that is deterministic and can be verified reliably.
- R2: That document states both remedies for an outcome that cannot be verified reliably: the criterion is changed to one that can be verified reliably, and where that is not possible the scenario is removed from the declared end-to-end set, with the removal always recorded together with its justification so nothing is dropped silently.
- R3: That document requires that state is fully reset between end-to-end scenarios, or between related groups of scenarios, so that the order in which scenarios run cannot affect any outcome.
- R4: That document states that when the cost of a reset grows out of proportion to the goal it serves, the approach must change instead of the cost being accepted.
- R5: The two obligations are presented there as binding rules, of the same terms and standing as the other end-to-end rules that document already carries, not as advice, recommendation or guidance.
- A1: Reading the document confirms that both obligations are present and stated as binding rules of the same standing as the end-to-end rules it already carries.
- A2: Reading the text confirms that both remedies for an outcome that cannot be verified reliably are stated: the criterion is changed to a reliably verifiable one, and failing that the scenario is removed with a recorded justification.
- A3: Reading the text confirms that the reset obligation covers scenarios and related groups of scenarios, makes scenario order unable to affect any outcome, and requires a change of approach when the reset cost becomes disproportionate.

### 2. Bound roles and agreement with the rules already in force
- R6: The document names the roles, stages and gates the obligations bind: every plan, specification, acceptance criterion, implementation, verification, review and release audit.
- R7: The end-to-end rules already present in that document remain in force and unchanged in meaning — the real user experience on the full product stack; no stub, fake screen, recorded transcript, simulated input or bypass of the product's own interface as evidence; separate verification of each independent user surface with the configuration that applies to it; and a missing capability blocking the work rather than the check being skipped.
- R8: The two obligations as stated in that document do not contradict the canonical end-to-end rule block every role receives, and state no differing condition, remedy or bound set.
- A4: Reading the text confirms that the bound set is named: every plan, specification, acceptance criterion, implementation, verification, review and release audit.
- A5: Reading the document confirms that the end-to-end rules present before the change are still in force, and that none was removed, softened or contradicted.
- A6: Comparing the two obligations in the document with the canonical end-to-end rule block every role receives confirms agreement in condition, remedy and bound set, with no contradiction.

### 3. Generality, language and review-only confirmation
- R9: The statement stays general: it carries no concrete scenario, incident, failure example, named provider, tool, credential or environment.
- R10: The added text is written in English, the artifact language of the project.
- A7: Reading the added text confirms that it is in English and carries no concrete scenario, incident, failure example, named provider, tool, credential or environment.
- A8: Reviewing the change confirms that correctness of the documentation was established by reading the text and that no automated check of documentation text was added.

## End-to-end Scope

—

## Scope Boundaries

- State both binding end-to-end obligations in the native context instruction document that every role reads before any other project instruction.
- State the remedies for each obligation there.
- Name the roles, stages and gates the obligations bind there.
- Keep the statement consistent with the canonical end-to-end rule block every role receives and with the other end-to-end rules already in that document.
- Changing product behaviour, runtime stages, stage ownership, gates or release policy.
- Changing any other instruction or documentation document.
- Adding, requiring or accepting an automated check that reads documentation text.
- Restating existing end-to-end rules in weaker or conflicting terms.

## Risks

- The native context instruction document is normally changed only on direct owner instruction; a reviewer who does not connect the edit to the owner's item that names it could reject the change, so the specification records that instruction explicitly.
- Stating the obligations through examples or observed failures would violate the rule that no concrete scenario enters a project instruction document and would be rejected at review; the text must state general rules only.
- Wording that differs from the canonical end-to-end rule block would leave two versions of the same rule in force; the text must agree with it.
- Restating the existing end-to-end rules while adding the new ones could accidentally narrow the prohibition of stand-in evidence or the blocker on a missing capability; those rules must stay untouched in meaning.
- A change might try to prove the edit with an automated check that reads documentation text, which the process forbids and which makes the work loop; confirmation is by reading the text.

## Open Questions

- None.

## Assumptions

- The native context instruction document read before any other is the project-level one that declares its own place first in the read order, ahead of the general agent instructions; the two obligations are already present in the general agent instructions and in the canonical end-to-end rule block every role receives, so only the first-read document is completed here.
- The two obligations sit with the existing end-to-end rule of that document, so a reader meets them beside the rules they extend.
- The wording mirrors the canonical end-to-end rule block every role receives, so both state the same condition, remedy and bound set.
- Because the change is documentation, the task is confirmed by review only and carries no automated check.
- The owner's instruction to reflect these two end-to-end rules in the native context instruction document is direct owner instruction sufficient to permit that edit, notwithstanding the standing rule that the document is otherwise changed only on direct owner instruction.

## Related Documents

- FORGEL.md
- AGENTS.md
- docs/prompts.md

## Revision History

- 1.0.0 — initial specification: state the two binding end-to-end obligations, their remedies and the roles, stages and gates they bind in the native context instruction document read before any other, confirmed by review only.
- 1.0.1 — work packages given titles; wording cleared of implementation detail.
- 1.0.2 — removed the remaining runtime wording from the language constraint.


## Summary

Added the two binding end-to-end obligations to FORGEL.md, the native context instruction document every role reads first, as two new bold bullets placed immediately after the existing end-to-end verification rule (D-112), which is left unchanged.

- Scenario outcome rule: every scenario exercised end-to-end must have an outcome that is deterministic and can be verified reliably; when it cannot, the criterion is changed to one that can be verified reliably, and failing that the scenario is removed from the declared end-to-end set with the removal always recorded together with its justification; binds every plan, specification, acceptance criterion, implementation, verification, review and release audit.
- State reset rule: state must be fully reset between end-to-end scenarios, or between related groups of scenarios, so scenario order cannot affect any outcome; reset cost must stay proportionate to the goal, and when it would grow out of proportion the approach must change instead of the cost being accepted; binds the same set of plans, specifications, acceptance criteria, implementations, verifications, reviews and release audits.

Both statements mirror the wording of the canonical end-to-end rule block in src/forgel/runtime_model.py, stay general (no scenario, incident, provider, tool, credential or environment), and are written in English. Correctness was established by reading the edited text; no automated check of documentation text was added, and no test command is changed.

## Files Changed

This task's own work only; work another task recorded is not part of it.

- `FORGEL.md`

## Commands

- none

## Final Test Output

```
not run
```

## Actions

- search_files: End-to-end|deterministic|reset @ FORGEL.md — Locate the existing end-to-end rule in FORGEL.md
- search_files: deterministic and can be verified reliably|fully reset @ src/forgel/runtime_model.py — Read the canonical end-to-end rule block wording
- read_file: FORGEL.md — Read the end-to-end rules section of FORGEL.md
- read_file: src/forgel/runtime_model.py — Read the canonical end-to-end block wording
- read_file: FORGEL.md — Read the remainder of the end-to-end bullet
- edit_file: FORGEL.md — Add the two binding end-to-end obligations to the first-read instruction document
- search_files: FORGEL\.md @ tests — Check no existing test depends on FORGEL.md wording
- read_file: FORGEL.md — Verify the final wording of the updated end-to-end rules
