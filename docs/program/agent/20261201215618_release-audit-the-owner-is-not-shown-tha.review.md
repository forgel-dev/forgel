# Task Review: Release audit: The owner is not shown that the delivered client can still be installed as a sta

- Task: `20261201215618_release-audit-the-owner-is-not-shown-tha`
- Project: `forgel-1d2bf685`
- Verdict: **PASS**
- Finished: 2026-12-01T23:10:30+00:00

## Summary

The task is a release-audit evidence task whose specification explicitly allows a verification-and-evidence contribution when the audited behaviour already holds, and the attributed change does exactly that: one new bounded test module that installs the real client with the real installer into a temporary HOME, runs the installed launcher from an unrelated directory, drives a deterministic stub engine that answers the version report in the recorded contract shape, and asserts the compatible-engine start plus all three refusals and the single-declaration behaviour. It reuses the existing installation harness instead of re-implementing it, documents why the combined-installation outcomes stay covered by the existing engine-installation tests rather than being duplicated, and removes no test. The QA gate (repository test plus the environment checks) passes on this tree, so the evidence actually executes; the file contains no debug leftovers, no secrets, and no product-code change outside the audit scope.

## Requirements

- FR-1 Installed copy: stable copy started by name from an unrelated working directory, states its version, unaffected by later source edits: pass — InstalledCopyTest covers the version report from an unrelated directory, invocation by name, and edits to a private source copy that the installed client must ignore.
- FR-2 Installed copy: reinstallation succeeds, leaves exactly one working copy, needs no network and no source: pass — test_installing_again_offline_leaves_one_working_copy reruns install.sh with PIP_NO_INDEX and dead proxies, checks one dist-info, one launcher, one profile marker, then deletes the source and re-runs the client.
- FR-3 Compatible engine: at or above the minimum the session starts with no compatibility notice: pass — CompatibleEngineTest runs the installed client against engines at exactly and above the declared minimum and asserts the session command is reached with no notice text on stderr.
- FR-4 Compatible engine: confirmation reads only the version report, writes nothing, requires no project or credential, leaves the engine unchanged: pass — The confirmation is observed as the recorded argv sequence [version --json] before [session --json]; a mode-and-content fingerprint of the engine directory plus a re-read of its version is compared before and after the start.
- FR-5 Refusals: missing or unstartable engine refused with the required minimum and an install action: pass — test_no_reachable_engine_names_the_minimum_and_the_install runs the installed client with no engine on PATH and asserts non-zero exit plus the declared minimum, a distinctive message fragment and the install action.
- FR-6 Refusals: too-old engine refused, naming the version found and the version required plus the newer-install action: pass — test_an_engine_below_the_minimum_names_both_versions derives a strictly lower version from the declaration and asserts both versions and the install action in stderr, and that session work never reached the engine.
- FR-7 Refusals: absent, refused or unusable version report refused, naming the minimum and the action, never presented as compatible: pass — RefusalTest derives its failing cases directly from the declared minimum and applies the shared assert_refused guard that requires non-zero exit, the minimum, the action and a recorded engine call sequence limited to the version query.
- FR-8 One minimum: a single declaration governs both startup confirmation and the combined installation: pass — OneDeclaredMinimumTest is present with an altered_source helper that rewrites the single MIN_ENGINE_VERSION declaration in a private checkout and requires the rewrite to match exactly one line, so a second or diverging declaration fails the test.
- FR-9 One minimum: combined installation keeps its four outcomes and the client-only restriction: pass — The module documents that the four outcomes and the client-only restriction remain covered by the existing engine-installation suite running the same installer and deliberately does not duplicate it, which matches the recorded assumption that existing gate coverage is confirmed rather than replaced.
- FR-10 / AC-10 Evidence: concrete, bounded proof of the installed copy against a compatible engine and each of the three refusals, enforced by the repository gate: pass — The new module is 509 lines of focused scenarios driven through the real installer and the installed launcher; the repository test gate passes on this tree, so a regression in installation or engine-version integration fails the gate.
- AC-9 Combined installation outcome reporting and client-only restriction are demonstrated: pass — Demonstrated by the pre-existing engine-installation tests that the new module names as the owner of that coverage; the change neither removes nor weakens them, and this is consistent with the specification's assumption about already-covered criteria.
- Rules: no weakened or deleted tests, no unrelated, temporary, debug or generated files, no documentation test: pass — The attributed diff adds one test module only; the detection report lists no test removals, the worktree is clean with no escalated files, and nothing in the change reads a documentation file.

## Blocking

- none

## Test Removals

- none


