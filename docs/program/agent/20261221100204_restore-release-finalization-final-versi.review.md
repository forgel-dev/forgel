# Task Review: Restore release finalization: final version in product files and a clean, pushed control repository

- Task: `20261221100204_restore-release-finalization-final-versi`
- Project: `forgel-1d2bf685`
- Verdict: **PASS**
- Finished: 2026-12-21T11:01:00+00:00

## Summary

The change restores release finalization in the release train: finalize_release once again runs the pre-release version finalization and refuses to continue while any internal alpha token remains in the release's product files, the control record is committed and pushed before the release is considered published, and a new shared check (_control_state_problem) verifies that the control repository has no uncommitted changes and that its local head matches the commit published on origin (via the new git_ops.remote_branch_sha). All publication paths (direct finalize, retry of a tagged release, and the periodic control push retry) now mark the release as incomplete instead of reporting success when the control state is dirty or not pushed, and the declared control end-to-end run was extended with the audit verdict-gate answer, a scripted completion-step finalizer that commits the uncommitted control records, release-id discovery, and assertions on the final version declarations in the release's product files plus the clean, pushed control repository. The diff is internally consistent, stays within the release finalization scope, adds no unrelated files, weakens no test and adds no documentation-reading checks; QA and the task test command pass. No concrete, verifiable defect was found in the attributed diff.

## Reviewed Change

The task's own work only, from the files and commits attributed to it; work
other tasks recorded before it or between its commits is not part of it.

- `src/forgel/git_ops.py`
- `src/forgel/release_train.py`
- `tests/e2e/run_control_e2e.py`
- `tests/test_release_train.py`

## Requirements

- Version replacement at publication (FR-1, AC-1): after publication every product file of the release that carried the internal alpha version carries the final version instead, and no internal alpha occurrence remains.: pass — finalize_release now calls prerelease.finalize_versions when the release is not yet marked finalized and then rescans the release's repositories with prerelease.scan_alpha_tokens, failing the release with an explicit 'internal pre-release versions remain' detail if any alpha token survives; the control e2e asserts the final version declarations in the release's product files.
- Consistent final version (FR-2, AC-2): all the release's product files show one and the same final version and none shows a different version.: pass — The alpha-token scan blocks finalization when any occurrence of the internal alpha version remains anywhere in the release's product files, so a partially replaced or divergent version cannot pass as published; the e2e checks the declared version with a version-declaration pattern.
- Clean and complete control state (FR-3, AC-3): after publication the control state has no pending local change and no control change absent from its published copy.: pass — _control_state_problem reports uncommitted control paths from git status_paths and compares the local head with the commit published on origin using the new git_ops.remote_branch_sha (ls-remote), and it is invoked after the control push in finalize_release, _retry_tagged_release and _finish_control_push; the e2e asserts the control repository is clean and matches its published copy.
- Publication completes only after finalization (FR-4, AC-5): a release is reported successfully published only when the final version is in the product files and the control state is clean and published.: pass — Version finalization failure, leftover alpha tokens, a failed control push or a dirty/unpushed control state all downgrade the release to partial/failed with a retry time and a recorded detail instead of leaving it released, on every publication and retry path touched by the diff.
- Control end-to-end protection (FR-5, AC-4): the declared control end-to-end run exercises both post-publication outcomes, passes both scenarios, and fails when either regresses.: pass — tests/e2e/run_control_e2e.py now provisions the control finalizer completion step and the audit verdict-gate answer, obtains the planned release id, drives the release to publication and asserts the final version in product files together with a clean, published control repository, so either regression fails the run.
- Scope and repository rules: one coherent change, no unrelated/temporary/generated files, no weakened or deleted tests, no documentation-reading checks, no new product component.: pass — The attributed files are limited to git_ops.py, release_train.py, the control e2e and the release-train unit suite; no test removals were detected, no documentation-reading check was added, and version numbering, audit and control-extraction behaviour are unchanged.

## Blocking

- none

## Test Removals

- none


