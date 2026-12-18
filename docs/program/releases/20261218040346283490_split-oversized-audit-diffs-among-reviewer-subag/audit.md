# Release audit 20261218040346283490_split-oversized-audit-diffs-among-reviewer-subag

- Round: 1
- Verdict: fail
- At: 2026-12-18T05:37:03+00:00

## Release scope

The whole recorded request.

## Summary

The change set delivers all three parts of the release scope: tail truncation is removed from the QA, failed-test and respec failure contexts (task 0, with long-context tests proving the tail arrives), planner ambiguities are now recorded owner questions that pause and resume the plan and are checked by the planning gate and the release audit (task 1), and oversized audit diffs are split among scoped reviewer subagents whose findings are handed back as evidence for re-verification (task 2, delivered in release_train.py with unit tests). The release unit suite (1820 tests) and the declared e2e set are green, the internal alpha version is the expected pre-publication state and nothing contradicts a recorded product decision. The release cannot pass as it stands because the audit-diff splitting requirement is covered by no accepted criterion: task 2's specification is still an empty stub that attributes the scope to an owner decision D-078 already settled, its requirements and acceptance lists are empty, and the release's coverage matrix still records that third of the milestone as uncovered with no task, acceptance or evidence.

## Findings

- [major] [requirement_gap] main: The audit-diff splitting requirement is delivered by task 2 but carries no recorded acceptance, and the release coverage still declares that third of the milestone uncovered. — The delivered behaviour and its unit tests look sound; the missing part is the accepted criterion that the release record can carry for it.
- [minor] [code_defect] main: The fit check for the audit diff measures only the diff and prompt tokens and ignores the other audit observation items, so the split is triggered conservatively or not at the right moment. — Other observation items are paged and read on demand, so this stays a sizing heuristic rather than a correctness defect.
- [minor] [code_defect] main: A chunk reviewer's model failure aborts the whole audit instead of degrading for that chunk. — The runtime retries model transport errors, so the audit recovers on the next attempt.
