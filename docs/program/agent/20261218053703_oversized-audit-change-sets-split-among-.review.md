# Task Review: Oversized audit change sets split among scoped reviewer subagents and their findings re-verified

- Task: `20261218053703_oversized-audit-change-sets-split-among-`
- Project: `forgel-1d2bf685`
- Verdict: **PASS**
- Finished: 2026-12-18T05:55:29+00:00

## Summary

The attributed change refines the release-audit fit decision and the chunked path in src/forgel/release_train.py: _audit_diff_fits now applies the required one-third/one-half measure against the audit model's context capacity and counts the rest of the audit material (audit instructions, release record, unit and end-to-end results, answer room); _audit_chunk_tokens caps each chunk at one third of the capacity so an oversized change set is always split into several chunks; _diff_blocks now keeps the diff preamble so no part of the change set is dropped; _aggregate_findings and the expanded chunk-path note pass every chunk reviewer's concrete findings to the auditor for re-verification against the full change set, read in parts, and state that unsupported findings must not appear; audit_release computes the observation once and feeds it into the fit measure. The audit prompt (AUDIT_PROMPT), the audit rules and the audit result shape are unchanged, the fitting path still runs in one pass with no chunk reviewer, and the new tests cover the fit boundaries, the rest-of-material influence, multiple chunks with scopes and preserved preamble, overlap aggregation, and end-to-end re-verification through the real audit_release path (diff pages served to the auditor, unsupported finding absent from the stored result). No tests were removed or weakened and no unrelated or generated files were committed.

## Reviewed Change

The task's own work only, from the files and commits attributed to it; work
other tasks recorded before it or between its commits is not part of it.

- `src/forgel/release_train.py`
- `tests/test_release_train.py`

## Requirements

- FR-1/AC-2: The audit measures the change set against the audit model's context capacity; about one third or less fits, between one third and one half fits only when the remaining half covers the rest of the audit material (release record, audit instructions, unit and e2e results, answer room), beyond one half is oversized.: pass — _audit_diff_fits implements exactly this: diff_tokens*3 <= window fits; diff_tokens*2 > window is oversized; the middle band checks diff + AUDIT_PROMPT + observation/units/e2e + answer room <= window. audit_release passes the release record, unit and e2e texts. test_audit_fit_measure_uses_one_third_and_one_half_of_capacity and test_audit_uses_the_rest_of_its_material_in_the_fit_measure exercise all three bands.
- FR-2/AC-1/AC-3: An oversized change set is divided into several chunks, each with a stated scope conveyed to its reviewer; overlapping chunks are accepted, findings of all chunk reviewers are aggregated into one set, and no part of the change set is left unexamined.: pass — _audit_chunk_tokens now caps a chunk at window//3, so an oversized change set yields at least two chunks; _split_audit_diff states a scope per chunk and allows overlap; _diff_blocks now retains the diff preamble in the first block, closing a gap where header/stat text was dropped. _aggregate_findings merges the findings of all chunk reviewers without imposing a once-only partition. test_change_set_beyond_the_fit_measure_splits_into_several_chunks and test_overlapping_chunk_findings_are_aggregated_into_one_set cover this.
- FR-3: Each chunk is examined by a reviewer subagent receiving the same audit task and rules limited to its chunk; it reports findings and does not return a final audit verdict.: pass — The chunk reviewer calls (_run_chunk_reviews) and their evidence-only treatment are unchanged; the chunk findings are forwarded as evidence with an explicit 'evidence, not a verdict' instruction and are never turned into the audit result directly (the test shows an unsupported chunk finding does not reach the stored audit).
- FR-4/FR-5/AC-4: The audit aggregates all chunk findings and re-verifies every concrete finding against the full change set, read in parts, before producing the result; unsupported findings are absent and supported findings are reported with confirmation from the full change set.: pass — _audit_chunk_message now embeds the aggregated findings, instructs re-verification against the full change set (diff pages) read in parts, and states that unsupported findings must not appear in the result. The runtime serves the full diff in pages via the existing context_page mechanism and uses only the auditor's final JSON. test_chunk_findings_are_verified_against_the_full_change_set drives the real audit_release path: the auditor receives both markers, requests diff page 1, and the stored result contains only the confirmed finding.
- FR-6/AC-5: A change set within the fit measure is audited in one pass with no chunks and no chunk reviewer, keeping the previous audit result for the same inputs.: pass — The single-pass path is unchanged apart from computing observation_text once (same value); _audit_diff_fits returns True below the fit measure and the chunk path is skipped. No prompt, item or parsing change affects the single-pass result.
- FR-7/AC-6 (review-only): The audit rules and the audit result shape are unchanged — no rule dropped, weakened or added for the chunked path; verdicts, severities and fields stay the same.: pass — AUDIT_PROMPT and _parse_audit are untouched; the chunk-path note only restates the required re-verification behaviour already present, and the stored audit keeps the same structure (verdict, summary, findings, coverage). No blocking/non-blocking policy change.

## Blocking

- none

## Test Removals

- none


