# Task Review: Declare deterministic-outcome and state-isolation rules for end-to-end work

- Task: `20261216115814_declare-deterministic-outcome-and-state-`
- Project: `forgel-1d2bf685`
- Verdict: **PASS**
- Finished: 2026-12-16T12:00:39+00:00

## Summary

The task adds two binding obligations to the single canonical source (E2E_RULES in src/forgel/runtime_model.py): deterministic, reliably verifiable scenario outcomes with ordered remedies (change the criterion, then remove from the declared set with a recorded justification) and full state reset between scenarios or related groups with a proportionate-cost clause. Both sentences state the binding reach over plan, specification, acceptance criterion, implementation, verification, review and release audit, and the delivered block header was aligned with that reach. Because E2E_RULES is rendered into the process model for every role, delivery to all named roles follows without any second mechanism; existing e2e rules and the declared scenario set/commands are untouched. AGENTS.md restates the two obligations verbatim, and docs/prompts.md summarizes them in binding terms without introducing a concrete scenario, incident, provider, tool or environment. tests/test_runtime_model.py adds assertions on E2E_RULES fragments and extends the existing all-roles delivery test so that removing either obligation or either remedy fails, and confirms the named roles (including the quality check and the controlling agent) and the pre-existing e2e rules still reach the delivered block; no test reads documentation. QA passed the local task test command. The change is internally consistent, scoped to the four attributed files, and contains no temporary or generated files.

## Reviewed Change

The task's own work only, from the files and commits attributed to it; work
other tasks recorded before it or between its commits is not part of it.

- `AGENTS.md`
- `docs/prompts.md`
- `src/forgel/runtime_model.py`
- `tests/test_runtime_model.py`

## Requirements

- FR-1/FR-2: the canonical e2e rules block states deterministic, reliably verifiable outcomes, with criterion replacement before scenario removal and a recorded justification for every removal.: pass — E2E_RULES gains a rule stating exactly this ordering and the mandatory recorded justification; wording keeps removal bound to outcomes that cannot be made reliably verifiable.
- FR-3/FR-6: both obligations are binding on every plan, specification, acceptance criterion, implementation, verification, review and release audit.: pass — Each new rule closes with that binding-reach sentence, and the delivered block header lists the same reach.
- FR-4/FR-5: state must be fully reset between scenarios or related groups so execution order cannot affect an outcome, at a proportionate cost, changing approach when the cost would grow out of proportion.: pass — The second new rule states the reset obligation, the proportionality requirement and the change-of-approach remedy.
- FR-7/FR-8: every named role (planner, requirements writer, coding agent, quality check, reviewer, release audit, controlling agent) receives both rules intact, carried by the same source as the other e2e rules.: pass — The rules live in E2E_RULES, which process_model renders for every role; no per-role restatement or second mechanism was introduced.
- FR-9: every pre-existing e2e rule stays in force with unchanged substance.: pass — The diff only appends to E2E_RULES and adjusts the block header; no earlier rule was edited or removed.
- FR-10/AC-7: the project's written guidance restates both obligations in binding terms consistent with the delivered block.: pass — AGENTS.md carries the two obligations verbatim; docs/prompts.md summarizes both in binding terms. The prompts.md summary omits the explicit 'approach must change' clause but restates the proportionate-cost obligation without weakening it, and the full wording is present in AGENTS.md and FORGEL.md.
- FR-11/AC-1/AC-3: automated checks fail when either obligation or either remedy is missing from the rules or the delivered block, and confirm every named role receives both.: pass — tests/test_runtime_model.py asserts the deterministic fragment set (rule, criterion replacement, removal, recorded justification, binding reach) and the state-isolation set (full reset, order independence, proportionate cost, approach change, binding reach) against both E2E_RULES and the delivered block for the named roles, and the existing all-roles delivery test now also asserts them.
- AC-6: every pre-existing e2e rule is still delivered to those roles.: pass — A dedicated check asserts the prior rules' fragments (full stack, no stub, external-call allowance, UI verification, independent surfaces, no-UI case, skipped check is never a pass) in the delivered block for each named role.
- AC-8: the written guidance gains no concrete scenario, incident, named provider, tool, credential or environment and no obligation is weakened.: pass — The AGENTS.md and docs/prompts.md additions are rule statements only; no example, incident or named tool/provider was introduced and no obligation was made optional.
- Non-goals and rules: no existing rule rewritten, no scenario or declared e2e command/set changed, no second mechanism beside the canonical block, no tests reading documentation, no unrelated or generated files.: pass — The attributed commit touches only the four expected files; no scenario, command or declared set was modified, and the tests exercise the code-owned model rather than documentation text.

## Blocking

- none

## Test Removals

- none


