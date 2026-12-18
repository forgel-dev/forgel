# Agent Run: Oversized audit change sets split among scoped reviewer subagents and their findings re-verified

- Task: `20261218053703_oversized-audit-change-sets-split-among-`
- Status: `done`
- Repository: `main`
- Steps: 17
- Finished: 2026-12-18T05:49:47+00:00

## Requirements

- see the task specification below

## Acceptance Criteria

- see the task specification below

## Constraints

- see the task specification below

## Assumptions

- none

## Test Removals

- none

## Context

- Window limit: 1000000 tokens (usable 800000)
- Sessions: 1
- Handoffs: 0
- Model calls: 17
- Estimated input tokens (all calls): 1596149
- Provider input/output tokens: 1826484 / 29724
- Provider cache hit/miss tokens: 1689088 / 137396
- Estimated prompt at the end: 143658 tokens
- State: not needed

## Specification (`docs/program/specs/20261218053703_oversized-audit-change-sets-split-among-.md`)

# Task Spec: Oversized audit change sets split among scoped reviewer subagents and their findings re-verified

## Document Information

| Field | Value |
|-------|-------|
| Feature | Oversized audit change sets split among scoped reviewer subagents and their findings re-verified |
| Project | — |
| Task | `20261218053703_oversized-audit-change-sets-split-among-` |
| Plan | `` |
| Repository | `main` |
| Status | Specification |
| Version | 1.0.0 |
| Created | 2026-12-18T05:40:31+00:00 |
| Source | Plan `` |
| Author | Forgel requirements writer |

## Research

—

## Overview

A release whose change set is larger than the release audit's available context cannot be reviewed in one pass. The audit must examine every part of such a change set without dropping content, weakening its rules or changing the audit result the release already consumes, while a change set small enough to fit must keep being audited exactly as it is now.

**Outcome:** The release audit handles a change set that exceeds its available context by dividing it into scoped chunks examined by reviewers, aggregating the findings those reviewers report and re-verifying every concrete finding against the full change set before returning the audit result; a change set that fits is audited in one pass; the audit rules and the audit result shape are unchanged.

## Product Intent

The owner decided (D-078) that the release audit must be able to review a release change set of any size: it measures the change set against the model's context capacity, and when the change set does not fit it splits the work among reviewer subagents that receive the same task and the same rules limited to their chunk; it aggregates their findings and re-verifies each concrete finding against the full change set before returning the audit verdict; a chunk reviewer's output is evidence rather than an accepted verdict; the audit prompt rules and audit result format stay preserved.

## User Experience

For a release whose change set is larger than the audit can hold at once, the owner's audit report still covers the whole release: the audit divides the work, findings appear only after being confirmed against the full change set, and the report keeps the form the owner already reads. For a release whose change set fits, nothing about the audit or its report changes.

## Roadmap

—

## Goals

- Releases whose change set exceeds the audit model's context are fully reviewed instead of partially or not at all.
- Findings produced during chunked review are checked against the full change set before they can appear in the audit result.
- Releases whose change set fits keep the single-pass audit and the audit result they had before.
- The audit rules and the audit result shape are not weakened by the change.

## Non-Goals

- Changing what the release change set contains; program-level documentation artifacts stay outside the audited change set.
- Changing the audit rules, the audit prompt text, the audit result shape, or the policy that turns findings into blocking or non-blocking ones.
- Changing the release finalizer, tagging and publication.
- Changing other audit and failure-context items of the same milestone (failure-context truncation, question-and-answer confirmation in the planning gate and release audit, end-to-end launch contract).
- Changing the existing native tool-calling paths of the agents.
- Adding a new external service or product surface for chunk reviewers.

## User Decisions

| ID | Decision | Source |
|----|----------|--------|
| — | The auditor must measure the diff against the model context limit and, when it does not fit, split it among reviewer subagents that receive the same task and rules limited to their chunk; chunks may overlap and no once-only rule applies; each chunk's scope is stated in the subagent's prompt; the auditor aggregates findings and re-verifies each concrete finding against the full diff before returning the audit result; subagent output is evidence, not an accepted verdict; the audit prompt rules and audit result format are preserved; the current code must be checked before the change. | D-078 — owner message, item 5b, recorded 2026-12-15 in docs/program/decisions.md |
| — | The four items under item 5 of the owner's message are follow-ups deferred after the release and are now handed to work as recorded. | D-081 — owner message, item 5, recorded 2026-12-15 in docs/program/decisions.md |

## Functional Requirements

- **FR-1**: The release audit measures the change set it is asked to review against the context capacity of the model it uses. The change set fits when it occupies about one third of that capacity or less, or up to one half when the remaining half covers everything else the audit needs — the release record, the audit instructions, the unit and end-to-end results and room for the answer. A change set beyond that is oversized.
- **FR-2**: For an oversized change set the audit decides by itself how to divide it into several chunks; each chunk has a stated scope, and that division and each chunk's scope are conveyed to the reviewer that receives the chunk. No rule requires a part of the change set to appear in exactly one chunk, so chunks may overlap where the same area of the code matters in different product paths.
- **FR-3**: Each chunk is examined by a reviewer subagent that receives the same audit task and the same audit rules as the audit itself, limited to that chunk. A chunk reviewer reports findings for its chunk; it does not return a final audit verdict.
- **FR-4**: The audit aggregates the findings reported for all chunks and then re-verifies every concrete finding against the full change set, read in parts, before it produces the audit result. A chunk reviewer's output is evidence to be checked and is never an accepted verdict.
- **FR-5**: A finding reaches the audit result only when the full change set supports it: a finding the full change set does not support is not reported as a finding of the audit result, and a supported finding is reported with the statement confirmed against the full change set.
- **FR-6**: A change set inside the fit measure is audited in one pass over the whole change set by the audit itself, with no chunking and no chunk reviewer, so that its audit result is the same as before this change.
- **FR-7**: The audit rules applied in chunk review and in re-verification are the existing audit rules unchanged — no rule is dropped, weakened or added for the chunked path — and the audit result keeps the shape the release already consumes: the same verdicts, the same severities and the same fields.

## User Stories

- As the owner, I want the release audit to examine a change set larger than the model's context in scoped chunks so that no part of the release escapes review.
- As the owner, I want the findings of chunk reviewers re-checked against the full change set so that an unsupported finding is not reported and a supported one is reported with evidence, and I want their output treated as evidence, not as a verdict.
- As the owner, I want a change set that fits to be audited in one pass exactly as before so that ordinary releases keep the same audit cost, rules and report.

## Acceptance Criteria

- **AC-1**: When a release's change set exceeds the fit measure of the audit's model, the change set is examined in several chunks, each chunk's scope is stated to the reviewer that received it, and no part of the change set is left unexamined.
- **AC-2**: A change set occupying about one third of the audit model's context capacity or less is treated as fitting; one occupying between one third and one half is treated as fitting when the remaining half covers the rest of the audit's material and as oversized when it does not; one clearly beyond one half is treated as oversized.
- **AC-3**: A division whose chunks overlap is accepted, the findings of all chunk reviewers are aggregated into one set, and no part of the change set is required to be covered exactly once.
- **AC-4**: Before the audit result is produced, every concrete finding from chunk reviewers is re-verified against the full change set; a finding the full change set does not support is absent from the audit result, and a supported finding is present with evidence drawn from the full change set.
- **AC-5**: A change set within the fit measure is audited in one pass with no chunks and no chunk reviewer, and the audit result for the same inputs is the one the audit produced before this change.
- **AC-6**: Reviewed: the audit rules and the audit result shape are unchanged — the same rules govern chunk review and re-verification, and the result keeps the same verdicts, severities and fields the release already consumed.

## Work Packages

### 1. Deciding whether the change set fits the audit context
- The release audit measures the change set it is asked to review against the context capacity of the model it uses. The change set fits when it occupies about one third of that capacity or less, or up to one half when the remaining half covers everything else the audit needs — the release record, the audit instructions, the unit and end-to-end results and room for the answer. A change set beyond that is oversized.
- A change set occupying about one third of the audit model's context capacity or less is treated as fitting; one occupying between one third and one half is treated as fitting when the remaining half covers the rest of the audit's material and as oversized when it does not; one clearly beyond one half is treated as oversized.

### 2. Chunked review with stated scopes, overlap allowed, findings aggregated
- For an oversized change set the audit decides by itself how to divide it into several chunks; each chunk has a stated scope, and that division and each chunk's scope are conveyed to the reviewer that receives the chunk. No rule requires a part of the change set to appear in exactly one chunk, so chunks may overlap where the same area of the code matters in different product paths.
- Each chunk is examined by a reviewer subagent that receives the same audit task and the same audit rules as the audit itself, limited to that chunk. A chunk reviewer reports findings for its chunk; it does not return a final audit verdict.
- When a release's change set exceeds the fit measure of the audit's model, the change set is examined in several chunks, each chunk's scope is stated to the reviewer that received it, and no part of the change set is left unexamined.
- A division whose chunks overlap is accepted, the findings of all chunk reviewers are aggregated into one set, and no part of the change set is required to be covered exactly once.

### 3. Re-verification of every concrete finding against the full change set
- The audit aggregates the findings reported for all chunks and then re-verifies every concrete finding against the full change set, read in parts, before it produces the audit result. A chunk reviewer's output is evidence to be checked and is never an accepted verdict.
- A finding reaches the audit result only when the full change set supports it: a finding the full change set does not support is not reported as a finding of the audit result, and a supported finding is reported with the statement confirmed against the full change set.
- Before the audit result is produced, every concrete finding from chunk reviewers is re-verified against the full change set; a finding the full change set does not support is absent from the audit result, and a supported finding is present with evidence drawn from the full change set.

### 4. Fitting change set audited in one pass; audit rules and result shape unchanged
- A change set inside the fit measure is audited in one pass over the whole change set by the audit itself, with no chunking and no chunk reviewer, so that its audit result is the same as before this change.
- The audit rules applied in chunk review and in re-verification are the existing audit rules unchanged — no rule is dropped, weakened or added for the chunked path — and the audit result keeps the shape the release already consumes: the same verdicts, the same severities and the same fields.
- A change set within the fit measure is audited in one pass with no chunks and no chunk reviewer, and the audit result for the same inputs is the one the audit produced before this change.
- Reviewed: the audit rules and the audit result shape are unchanged — the same rules govern chunk review and re-verification, and the result keeps the same verdicts, severities and fields the release already consumed.

## End-to-end Scope

—

## Scope Boundaries

- Measuring the release change set against the context capacity of the audit's model and treating a change set that does not fit as oversized.
- The audit's own division of an oversized change set into several chunks with stated scopes, including overlapping chunks.
- Handing each chunk to a reviewer subagent that receives the same audit task and audit rules limited to its chunk.
- Aggregating the findings reported by all chunk reviewers.
- Re-verifying every concrete finding against the full change set, delivered in parts, before the audit result is produced.
- Keeping the single-pass audit for a change set that fits and keeping the existing audit rules and audit result shape.
- Proving the oversized path, the fit boundary, overlapping aggregation, re-verification of findings and the unchanged single-pass result as part of the release's normal verification and review.
- Changing what the release change set contains; program-level documentation artifacts stay outside the audited change set.
- Changing the audit rules, the audit prompt text, the audit result shape, or the policy that turns findings into blocking or non-blocking ones.
- Changing the release finalizer, tagging and publication.
- Changing other audit and failure-context items of the same milestone (failure-context truncation, question-and-answer confirmation in the planning gate and release audit, end-to-end launch contract).
- Changing the existing native tool-calling paths of the agents.
- Adding a new external service or product surface for chunk reviewers.

## Risks

- The context capacity of the audit model must be known and correct; a wrong or defaulted capacity can misclassify a change set and either overflow the audit's context or chunk a change set needlessly.
- The declared real-run scenarios contain no release whose change set exceeds the audit's context, so this behaviour is proven by the repository's own checks and by review; a real-run scenario would be additional scope the owner must request.
- Very large releases may require many chunk reviewers plus re-verification, raising audit cost and duration.
- Re-verification reads the full change set in parts; a skipped part can wrongly confirm or dismiss a finding.
- If the audit already delivers the change set to the model in parts, a second path for chunk review could diverge from it; the change must reuse the existing delivery.
- Chunk reviewers may report speculative findings; re-verification is the deciding check, and a weak re-verification would let unsupported findings into the audit result.

## Open Questions

- None.

## Assumptions

- The existing audit already delivers the change set to the model in parts; that delivery, the existing audit rules and the existing audit result format are the starting point and are reused rather than duplicated.
- The composition of the change set is already settled: program-level documentation artifacts are excluded from the audited change set, and this task does not change that.
- The context capacity of the audit model is known to the audit, and the fit measure follows the owner's rule: about one third of the capacity, or up to one half when the rest of the audit's material fits in the remaining half.
- Chunk reviewers are reviewers of the release audit that use the same configured audit model; they are not a new external service or a new user surface.
- The existing audit prompt rules and audit result format remain the reference for both paths; a chunk reviewer receives the same task and rules with only its chunk's stated scope added.
- Findings keep the severities and blocking policy the audit result already defines; re-verification changes only whether a finding is reported, not how a reported finding is classified.

## Related Documents

- docs/program/decisions.md
- docs/program/state.md

## Revision History

- 1.0.0 — 2026-12-18 — Initial task specification for the release audit chunking behaviour.
- 1.1.0 — 2026-12-18 — Grouped requirements and acceptance criteria into cohesive work packages of at most four acceptance criteria each and removed implementation wording.
- 1.2.0 — 2026-12-18 — Work packages now carry explicit titles.


## Summary

Adjusted the release audit's chunking path to the specification's fit measure and re-verification requirements. The fit decision now treats a change set occupying one third of the audit model's context capacity or less as fitting, treats it as oversized beyond one half, and in between fits only when the audit instructions, release record, unit and end-to-end results and answer room still fit in the remaining capacity. Chunk sizes are capped at one third of the capacity so an oversized change set is split into several chunks, the repository diff preamble is kept in the first chunk so no part of the change set is unexamined, and all chunk reviewer findings are aggregated into one set that the auditor is explicitly told to re-verify in parts against the full change set, omitting unsupported findings and keeping supported ones confirmed against the full change set. The single-pass audit, audit rules and audit result shape are unchanged. Added tests for the one-third/half fit boundaries, audit integration with the rest of the audit material, multi-chunk coverage, overlapping chunk aggregation and re-verification against the full change set; the release train test module passes (115 tests).

## Files Changed

This task's own work only; work another task recorded is not part of it.

- `src/forgel/release_train.py`
- `tests/test_release_train.py`

## Commands

- `["python3", "-m", "unittest", "tests.test_release_train", "-k", "oversized"]` → exit 0
- `["ls", "docs/program/agent"]` → exit 0
- `["wc", "-l", "docs/program/agent/20261218053703_oversized-audit-change-sets-split-among-.transcript.jsonl", "docs/program/agent/20261218041153_split-oversized-audit-diffs-among-review.transcript.jsonl"]` → exit 0
- `["python3", "-c", "from forgel.release_train import AUDIT_PROMPT; from forgel.tokens import count_tokens; print(count_tokens(AUDIT_PROMPT, '')); print(count_tokens(AUDIT_PROMPT, 'gpt-4o')); print(len(AUDIT_PROMPT))"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_release_train", "-k", "oversized"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_release_train"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_release_train"]` → exit 0

## Final Test Output

```
...................................................................................................................
----------------------------------------------------------------------
Ran 115 tests in 222.477s

OK

```

## Actions

- search_files: release_audit|RunAudit|audit change set|change_set|diff @ src/forgel — locate the release audit implementation
- list_files — see module layout
- search_files: def .*audit|chunk|subagent|PAGE_CHARS|context_window @ src/forgel/release_train.py — find audit and chunk-related code
- read_file: src/forgel/context_window.py — context capacity helpers
- read_file: src/forgel/release_train.py — read audit prompt rules
- read_file: src/forgel/release_train.py — read audit helpers
- read_file: src/forgel/release_train.py — read chunk review helpers and audit_release
- read_file: src/forgel/release_train.py — read rest of audit_release
- search_files: _audit_diff_fits|_split_audit_diff|_run_chunk_reviews|review_chunk|_audit_chunk_tokens|_audit_window @ tests — check existing tests for chunking
- search_files: def budget_for|class .*Budget|usable|reserve @ src/forgel — understand context budget helper
- read_file: src/forgel/session_context.py — understand budget_for and fit measure
- read_file: tests/test_release_train.py — read existing chunking tests
- bash: ls -la docs/program/agent/20261218053703_oversized-audit-change-sets-split-among-* 2>/dev/null | head -20 — check if this task has a transcript and artifacts
- bash: ls docs/program/agent/ | grep 20261218053703 || true — check task artifacts for this task id
- run: ['python3', '-m', 'unittest', 'tests.test_release_train', '-k', 'oversized'] — run existing chunking tests
- search_files: def project_model_name|models\.context_window|context_window @ src/forgel — understand model context configuration
- run: ['ls', 'docs/program/agent'] — check for task artifacts and transcript
- search_files: 20261218053703 @ docs/program — find task records or review feedback
- read_file: docs/program/agent/20261218041153_split-oversized-audit-diffs-among-review.md — read prior task spec for context
- read_file: docs/program/agent/20261218041153_split-oversized-audit-diffs-among-review.review.md — read review findings on the prior implementation
- run: ['wc', '-l', 'docs/program/agent/20261218053703_oversized-audit-change-sets-split-among-.transcript.jsonl', 'docs/program/agent/20261218041153_split-oversized-audit-diffs-among-review.transcript.jsonl'] — check transcript sizes
- read_file: docs/program/agent/20261218053703_oversized-audit-change-sets-split-among-.transcript.jsonl — read current task transcript for prior attempt context
- read_file: src/forgel/release_train.py — read audit prompt beginning and imports
- read_file: tests/test_release_train.py — read test imports and setup
- read_file: src/forgel/project_config.py — check model config capacity fields
- run: ['python3', '-c', "from forgel.release_train import AUDIT_PROMPT; from forgel.tokens import count_tokens; print(count_tokens(AUDIT_PROMPT, '')); print(count_tokens(AUDIT_PROMPT, 'gpt-4o')); print(len(AUDIT_PROMPT))"] — measure audit prompt tokens for fit thresholds
- search_files: _audit_chunk_tokens|_audit_diff_fits|_audit_window|_subagent_findings|_audit_chunk_message @ tests — check all imports/usages of helpers in tests
- read_file: src/forgel/tokens.py — understand token counting for fit tests
- edit_file: src/forgel/release_train.py — implement the one-third/half fit measure with remaining audit material
- edit_file: src/forgel/release_train.py — keep each chunk within the fit measure so oversized sets split into several chunks
- edit_file: src/forgel/release_train.py — keep the repository diff preamble in the first chunk so no part is left unexamined
- edit_file: src/forgel/release_train.py — aggregate all chunk findings into one set and state the re-verification requirement
- edit_file: src/forgel/release_train.py — hoist the release record text so the fit measure includes it
- edit_file: src/forgel/release_train.py — pass the rest of the audit material into the fit measure
- run: ['python3', '-m', 'unittest', 'tests.test_release_train', '-k', 'oversized'] — verify chunking tests after changes
- run: ["python3", "-m", "unittest", "tests.test_release_train.ReleaseTrainTest.test_the_audit_audits_directly_when_the_diff_fits", "tests.test_release_train.ReleaseTrainTest.test_the_audit_delegates_a_chunk_and_rechecks_its_findings"] — verify single-pass and manual delegation paths still pass
- edit_file: tests/test_release_train.py — import helpers for the new audit chunking tests
- edit_file: tests/test_release_train.py — add tests for fit measure, chunk coverage, aggregation and re-verification
- run: ['python3', '-m', 'unittest', 'tests.test_release_train'] — run the changed release train test module
