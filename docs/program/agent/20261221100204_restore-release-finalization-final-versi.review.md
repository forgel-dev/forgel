# Task Review: Restore release finalization: final version in product files and a clean, pushed control repository

- Task: `20261221100204_restore-release-finalization-final-versi`
- Project: `forgel-1d2bf685`
- Verdict: **PASS**
- Finished: 2026-12-21T13:38:34+00:00

## Summary

The attributed change restores post-publication finalization in the release train: finalize_release now runs the version finalizer when needed, refuses to continue while internal alpha tokens remain in the release's product files, and a new control-state check verifies that the control repository has no pending local change and that its local HEAD matches what origin publishes (via a new git_ops remote_branch_sha helper that uses env-scoped auth, never the token in argv/URL). The release is downgraded to partial/failed with a retry and the failure recorded in the control record whenever the control push fails or the published state does not match, so a release is no longer reported as complete with stale alpha versions or an incomplete control repository; the tagged/partial retry paths now re-commit the record, push and re-verify through _finish_control_push. The declared control end-to-end run gains assertions and scripted finalizer/completion answers that exercise the version replacement and the clean, published control state, and unit tests in tests/test_release_train.py cover the new paths. QA passed the task command and the local + environment.yaml gates, so both control scenarios pass. The only observation is cosmetic: a leftover unused `control_problem` local in finalize_release, which has no behavioural effect.

## Reviewed Change

The task's own work only, from the files and commits attributed to it; work
other tasks recorded before it or between its commits is not part of it.

- `src/forgel/git_ops.py`
- `src/forgel/release_train.py`
- `tests/e2e/run_control_e2e.py`
- `tests/test_release_train.py`

## Requirements

- Version replacement at publication (FR-1/AC-1): product files carrying the internal alpha version carry the published final version after publication: pass — finalize_release invokes prerelease.finalize_versions when the release is not yet finalized, and the control e2e exercises a pyproject replacement from 0.1.0-alpha.1 to 0.1.0 through the scripted finalizer.
- Consistent final version (FR-2/AC-2): no remaining alpha occurrence and one final version across the release's product files: pass — finalize_release scans for remaining alpha tokens with prerelease.scan_alpha_tokens and fails the release with a message listing any residue before continuing to publication.
- Clean and complete control state (FR-3/AC-3): no pending local control change and no control change absent from the published copy: pass — _control_state_problem checks git status paths and compares the local branch HEAD with origin's published branch HEAD through git_ops.remote_branch_sha; the finalize and retry paths commit the control record, push it and then verify this state.
- Publication completes only after finalization (FR-4/AC-5): a release is reported complete only with final versions and a clean, published control state: pass — On alpha residue, finalizer failure, push failure or a published-state mismatch the release status is set to partial or failed with a retry time and the failure detail recorded, instead of staying released.
- Control end-to-end protection (FR-5/AC-4): the declared control run asserts both outcomes, passes both scenarios and fails on regression: pass — tests/e2e/run_control_e2e.py adds the finalizer/completion scripted client and version/control-state assertions against local bare remotes; QA reports the declared command passing with both control scenarios.
- No unrequested feature, unrelated file or weakened test in the attributed change: pass — Only git_ops.py, release_train.py, the control e2e and its unit tests are attributed; no test removals were detected and the new helper and checks serve the stated requirements only. Documentation is untouched.

## Blocking

- none

## Test Removals

- none


