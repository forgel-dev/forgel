# Task Review: Split oversized audit diffs among reviewer subagents and re-verify findings

- Task: `20261218041153_split-oversized-audit-diffs-among-review`
- Project: `forgel-1d2bf685`
- Verdict: **PASS**
- Finished: 2026-12-18T04:47:21+00:00

## Summary

The attributed change implements D-078 in the release auditor: it measures the full change-set diff against the configured model context window (`_audit_window`, `_audit_diff_fits`), and when the diff does not fit, splits it into per-repository, per-file or line-ranged chunks that state their scope (`_split_audit_diff`, `_split_diff_block`, `_slice_lines`), runs one reviewer subagent per chunk with the unchanged AUDIT_PROMPT and a chunk-scoped instruction (`_subagent_messages`, `_complete_review_subagent`, `_run_chunk_reviews`), and appends the aggregated subagent findings to the auditor's first message as evidence that must be re-verified against the `diff:<repo>` pages before the final verdict (`_subagent_findings`, `_audit_chunk_message`). Chunks overlap at the boundary line and long lines are split, so no once-only or lossy partition is imposed. The existing `review_chunk` path is refactored onto the same helpers with behaviour preserved, AUDIT_PROMPT and the audit result handling are untouched, and the paging/self-verification loop of the auditor is unchanged. Only `src/forgel/release_train.py` and `tests/test_release_train.py` are carried by the task's commit, no tests were removed, and QA's declared checks pass. The task specification itself is incomplete (the requirements writer failed and the document records that the scope needs an owner decision, leaving no explicit functional requirements or acceptance criteria), so the review was made against the recorded owner decision D-078 and the specification's Overview; the delivered behaviour matches them. Minor, non-blocking observations: `_audit_diff_fits` compares only the diff and AUDIT_PROMPT tokens against the usable budget and ignores the other paged context items, and a subagent transport failure inside `_run_chunk_reviews` propagates to the enclosing audit error path rather than degrading per chunk.

## Reviewed Change

The task's own work only, from the files and commits attributed to it; work
other tasks recorded before it or between its commits is not part of it.

- `src/forgel/release_train.py`
- `tests/test_release_train.py`

## Requirements

- The auditor measures the whole release diff against the model context limit and audits it directly when it fits (D-078; spec Overview).: pass — `_audit_window` resolves the project model context window (falling back to settings), `_audit_diff_fits` compares counted diff tokens against the usable budget, and the chunking branch is entered only when the diff does not fit.
- An oversized diff is split into chunks with a stated scope, and each chunk is handed to a reviewer subagent with the same audit task and rules limited to that chunk.: pass — `_split_audit_diff`/`_split_diff_block` build chunks each carrying a `scope`; `_subagent_messages` sends the unchanged AUDIT_PROMPT plus the scope and chunk-only instructions, and `_run_chunk_reviews` runs one subagent per chunk.
- Chunks may overlap and no once-only rule applies.: pass — `_slice_lines` repeats the boundary line in the following chunk and `_split_long_text` slices single oversized lines; overlapping content is never filtered out.
- The auditor aggregates subagent output as evidence, not a verdict, and re-verifies each concrete finding against the full diff (paged context) before returning the audit result.: pass — `_subagent_findings` extracts findings, `_audit_chunk_message` injects them as explicit evidence with an instruction to re-check each finding against the `diff:<repo>` pages; the auditor's paging loop and JSON result path are unchanged.
- Existing audit prompt rules and the audit result format are preserved.: pass — AUDIT_PROMPT, the `_parse_audit` handling and the response loop are untouched apart from hoisting the model name into a local variable.
- The change is internal to one repository, includes every needed file, and excludes unrelated, temporary, debug or generated files; no tests are removed.: pass — Only `src/forgel/release_train.py` and `tests/test_release_train.py` are in the task commit; no test removals were detected and the added tests cover the splitting helpers and the chunked audit path.

## Blocking

- none

## Test Removals

- none


