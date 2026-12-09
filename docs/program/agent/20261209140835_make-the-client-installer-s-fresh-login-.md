# Agent Run: Make the client installer's fresh-login-shell check wait for and report the shell's own answer

- Task: `20261209140835_make-the-client-installer-s-fresh-login-`
- Status: `done`
- Repository: `code`
- Steps: 72
- Finished: 2026-12-09T15:19:34+00:00

## Requirements

- see the task specification below

## Acceptance Criteria

- see the task specification below

## Constraints

- see the task specification below

## Assumptions

- The fresh login shell is the newly started login shell the installer already uses to confirm that the installed client is reachable from a new terminal; the task changes how that shell's answer is awaited and reported, not what is installed.
- The installation location, the configuration change that makes the client reachable from a new terminal, and the acquisition of the client release remain as they are; only the verification and its reporting change.
- The upper bound is generous enough that a shell answering after several seconds still yields a verdict from its own answer; the concrete value is an implementation decision and is not stated in documentation.
- A slow-answering and a never-answering shell are produced within the repository's own checks by making a real login shell delay or stay silent, so the checks exercise a real process and not a stand-in for the verification.
- Where the rules of the verdict appear to conflict, the shell's own answer wins: only an explicit report from the shell decides, and the bound can only ever produce a failure.
- The installer's human-readable messages are judged by reading them; their correctness is not established by an automated check.
- The interactive terminal client surface is untouched by this task, so the work is proven by the repository's own checks.
- The reviewer's defect referred to a check in the task's own test file, so it was restored there under its original name rather than reintroduced into a pre-existing file.
- The restored check drives a real login shell whose own startup file makes it end with its own nonzero status inside the bound, since that is the failing verification path the installer must explain.

## Test Removals

- none

## Context

- Window limit: 1000000 tokens (usable 800000)
- Sessions: 1
- Handoffs: 0
- Model calls: 72
- Estimated input tokens (all calls): 4395214
- Provider input/output tokens: 5791744 / 72494
- Provider cache hit/miss tokens: 5622912 / 168832
- Estimated prompt at the end: 40593 tokens
- State: not needed

## Specification (`docs/program/specs/20261209140835_make-the-client-installer-s-fresh-login-.md`)

# Task Spec: Make the client installer's fresh-login-shell check wait for and report the shell's own answer

## Document Information

| Field | Value |
|-------|-------|
| Feature | Make the client installer's fresh-login-shell check wait for and report the shell's own answer |
| Project | — |
| Task | `20261209140835_make-the-client-installer-s-fresh-login-` |
| Plan | `20261207103924_make-the-forgel-code-terminal-client-cho` |
| Repository | `code` |
| Status | Specification |
| Version | 1.0.0 |
| Created | 2026-12-09T14:08:35+00:00 |
| Source | Plan `20261207103924_make-the-forgel-code-terminal-client-cho` |
| Author | Forgel requirements writer |

## Research

—

## Overview

The client's installer verifies that a fresh login shell can reach the installed client, but today that verification abandons the shell after a short fixed interval, so a shell that answers later is judged without its own answer; the timeout decision races a watchdog so a bound can be reached and still be read as a pass or left silent. As a result the installer can declare a successful installation while a new terminal cannot find the client, and the owner receives neither the resolved location nor a next step.

**Outcome:** The installer's fresh-login-shell verification is decided by what that shell answers: it waits for the shell to finish, treats a shell that answers well after a short fixed interval the same way as a fast one, reports a bound being reached as an explicit failure that says the shell did not answer, and reports a shell's own nonzero outcome as that step's outcome rather than a timeout. Every run states what the fresh session resolved — the location where the client was found, or a plain statement that it was not found — and a failing verification explains the configuration change made, where the client was placed, what the fresh session resolved and a concrete next step, and never claims a successful installation. The installation itself is unchanged: the same location, the configuration change applied once, and a repeat run changing nothing else in the owner's configuration. The repository's own checks cover a slow-answering and a never-answering shell and fail when either is misjudged, while no existing check is deleted, skipped or weakened and no automated check has documentation text as its subject.

## Product Intent

A stable installed copy of Forgel Code must be usable from a new terminal without the owner hand-repairing the installation. The delivered installation must work as shipped, and the installer itself must say what happened instead of leaving the owner to diagnose why a new terminal cannot find the client.

## User Experience

The owner runs the single installation command and, at the end, reads plainly where the client was installed, which configuration change was made, and what a brand-new login shell resolved — the exact location at which the client was found, or a clear statement that it was not found. If a new shell takes several seconds to answer, the installer waits and reports that answer; if the shell never answers, the installer stops at its bound, says so, and gives a concrete next step instead of claiming success. When the run succeeds, the owner opens a new terminal and types the client command, and it starts without editing anything by hand.

## Roadmap

—

## Goals

- The installer decides the fresh-login-shell verification from the shell's own answer, including for shells that answer well after a short fixed interval.
- Reaching the verification's upper bound always produces an explicit failure that the shell did not answer, never a pass and never silence.
- The installer tells the owner what the fresh session resolved, where the client was placed, which configuration change was made and what to do next on failure.
- A failed verification is never reported as a successful installation, and a passed verification is reported as success.
- The existing installation behaviour is preserved, including the single application of the configuration change and idempotence of a repeat run.
- The repository's own checks prove the behaviour for a slow-answering and a never-answering shell, without deleting, skipping or weakening any existing check and without any check on documentation text.

## Non-Goals

- Changing the interactive terminal client's screen, input handling, live progress or keyboard behaviour
- Changing where the client is installed, or adding further installation modes such as isolated environments or additional package flows
- Changing the engine or its project and version behaviour
- Changing the acquisition of the client release or the version it refers to
- Deleting or relaxing installer checks that are unrelated to the fresh-login-shell verification
- Assigning versions, creating tags or publishing releases
- Adding any automated check whose subject is documentation text

## User Decisions

| ID | Decision | Source |
|----|----------|--------|
| — | The owner will not hand-edit configuration or otherwise repair a misbehaving installer by hand; the delivered installation must work as shipped. | D-024, user decision log |
| — | The installation must work as shipped, including from a new terminal after install; a stable installed copy is required rather than running from a working copy of the sources. | D-027, user decision log |
| — | Verification on stubs or simulated input does not count; the real behaviour must be exercised. | D-020, user decision log |
| — | Automated checks whose subject is documentation text are forbidden; correctness of documentation is judged by reading it. | D-023, user decision log; reinforced by the project rule recorded as D-106 |
| — | Documentation states behaviour and contracts, never volatile implementation details such as timings or runtime bounds. | D-109, project rules |

## Functional Requirements

- **FR-1**: The fresh-login-shell verification waits for that shell to finish answering and takes its verdict from that answer, so a shell that needs several seconds still yields a verdict based on its own answer instead of being abandoned after a short fixed interval.
- **FR-2**: The verdict is decided only by what the fresh login shell reports: the verification passes when that shell resolves the installed client and fails when that shell reports it does not resolve it.
- **FR-3**: The verification is limited by an upper bound, and reaching that bound is always a failure accompanied by a message that the shell did not answer, never a pass and never silence.
- **FR-4**: When the verification ends inside the bound with the shell's own nonzero outcome, the installer reports that step's own outcome rather than a timeout, and that report is distinguishable from the bound being reached.
- **FR-5**: Every run records in the installer's own output what the fresh session resolved — the location at which the installed client was found, or a plain statement that it was not found — and that record is present both when the verification passes and when it fails.
- **FR-6**: When the verification fails, the installer's message states the configuration change it made, the location where the client was placed, what the fresh session resolved, and a concrete next step for the owner.
- **FR-7**: A run whose verification failed never reports a successful installation, and a run whose verification passed reports success.
- **FR-8**: The existing installation behaviour is kept: the client is placed in the same location as before, the configuration change is applied exactly once, and a repeated run changes nothing else in the owner's configuration.
- **FR-9**: The repository's own check suite finishes with no failures, with no existing check deleted, skipped or weakened to achieve that, and with no automated check whose subject is documentation text.
- **FR-10**: The repository's own checks exercise the verification with a fresh login shell that answers well after a short fixed interval and with one that never answers, and they fail when a non-answering shell would be treated as a pass and when the verdict the installer reports does not follow what the shell answered.

## User Stories

- As the owner installing the client, I want the installer to wait for a new login shell's real answer so that a slow shell is not judged as if it had failed.
- As the owner, I want the installer to say where the client was found or that it was not found, so that I do not have to investigate a silent installation myself.
- As the owner, I want a failed verification to tell me which configuration change was made, where the client was placed and what to do next, so that I can resolve the situation without guessing.
- As the owner, I want a run that failed verification never to look like a successful installation, so that I can trust the outcome the installer reports.
- As a maintainer, I want the repository's own checks to fail when a silent shell is accepted as a pass or when the verdict ignores the shell's answer, so that this defect cannot return unnoticed.

## Acceptance Criteria

- **AC-1**: A deliberately slow fresh login shell that resolves the installed client only after several seconds yields a pass taken from that shell's own answer, with no timeout message reported for it — judged by the repository's own checks.
- **AC-2**: A fresh login shell that ends inside the bound having reported that it does not resolve the installed client yields a failure that reports that shell's own nonzero outcome and is distinguishable from a timeout — judged by the repository's own checks.
- **AC-3**: A fresh login shell that never answers makes the installer end the verification at its upper bound with a failure and a message that the shell did not answer, never a pass and never silence — judged by the repository's own checks.
- **AC-4**: No path through the verification produces a verdict that differs from what the fresh login shell itself reported — judged by the repository's own checks.
- **AC-5**: On both a passing and a failing verification, the installer's output states what the fresh session resolved — the location at which the client was found, or a plain statement that it was not found — judged by the repository's own checks.
- **AC-6**: On a failing verification, the installer's output names the configuration change it made, the location where the client was placed, what the fresh session resolved, and a concrete next step — judged by review of the text the installer produces.
- **AC-7**: A run with a failing verification ends without any statement of a successful installation, while a run with a passing verification states that the installation succeeded — judged by the repository's own checks.
- **AC-8**: After a passing run the client is at the same location as before this change, the configuration change appears exactly once, and a second run of the installer leaves the rest of the owner's configuration unchanged — judged by the repository's own checks.
- **AC-9**: The repository's own check suite finishes with no failures, and review confirms that no pre-existing check was deleted, skipped or weakened and that no automated check has documentation text as its subject — judged by the repository's own checks and by review.
- **AC-10**: The repository's own checks fail when a fresh login shell that never answers would be accepted as a pass, and when the verdict the installer reports does not follow what the shell answered — judged by the repository's own checks.

## Work Packages

### 1. A verdict taken from the fresh shell's own answer, bounded and distinguishable
- The fresh-login-shell verification waits for that shell to finish answering and takes its verdict from that answer, so a shell that needs several seconds still yields a verdict based on its own answer instead of being abandoned after a short fixed interval.
- The verdict is decided only by what the fresh login shell reports: the verification passes when that shell resolves the installed client and fails when that shell reports it does not resolve it.
- The verification is limited by an upper bound, and reaching that bound is always a failure accompanied by a message that the shell did not answer, never a pass and never silence.
- When the verification ends inside the bound with the shell's own nonzero outcome, the installer reports that step's own outcome rather than a timeout, and that report is distinguishable from the bound being reached.
- A deliberately slow fresh login shell that resolves the installed client only after several seconds yields a pass taken from that shell's own answer, with no timeout message reported for it — judged by the repository's own checks.
- A fresh login shell that ends inside the bound having reported that it does not resolve the installed client yields a failure that reports that shell's own nonzero outcome and is distinguishable from a timeout — judged by the repository's own checks.
- A fresh login shell that never answers makes the installer end the verification at its upper bound with a failure and a message that the shell did not answer, never a pass and never silence — judged by the repository's own checks.
- No path through the verification produces a verdict that differs from what the fresh login shell itself reported — judged by the repository's own checks.

### 2. Recording and explaining what the fresh session resolved
- Every run records in the installer's own output what the fresh session resolved — the location at which the installed client was found, or a plain statement that it was not found — and that record is present both when the verification passes and when it fails.
- When the verification fails, the installer's message states the configuration change it made, the location where the client was placed, what the fresh session resolved, and a concrete next step for the owner.
- On both a passing and a failing verification, the installer's output states what the fresh session resolved — the location at which the client was found, or a plain statement that it was not found — judged by the repository's own checks.
- On a failing verification, the installer's output names the configuration change it made, the location where the client was placed, what the fresh session resolved, and a concrete next step — judged by review of the text the installer produces.

### 3. Verdict consistency and the preserved installation
- A run whose verification failed never reports a successful installation, and a run whose verification passed reports success.
- The existing installation behaviour is kept: the client is placed in the same location as before, the configuration change is applied exactly once, and a repeated run changes nothing else in the owner's configuration.
- A run with a failing verification ends without any statement of a successful installation, while a run with a passing verification states that the installation succeeded — judged by the repository's own checks.
- After a passing run the client is at the same location as before this change, the configuration change appears exactly once, and a second run of the installer leaves the rest of the owner's configuration unchanged — judged by the repository's own checks.

### 4. Repository checks for slow-answering and non-answering shells
- The repository's own check suite finishes with no failures, with no existing check deleted, skipped or weakened to achieve that, and with no automated check whose subject is documentation text.
- The repository's own checks exercise the verification with a fresh login shell that answers well after a short fixed interval and with one that never answers, and they fail when a non-answering shell would be treated as a pass and when the verdict the installer reports does not follow what the shell answered.
- The repository's own check suite finishes with no failures, and review confirms that no pre-existing check was deleted, skipped or weakened and that no automated check has documentation text as its subject — judged by the repository's own checks and by review.
- The repository's own checks fail when a fresh login shell that never answers would be accepted as a pass, and when the verdict the installer reports does not follow what the shell answered — judged by the repository's own checks.

## End-to-end Scope

—

## Scope Boundaries

- Waiting for the fresh login shell to finish answering and basing the verdict on that answer, including shells that answer well after a short fixed interval
- A bounded verification whose bound being reached is always a failure stating that the shell did not answer
- Distinguishing the shell's own nonzero outcome from a timeout in what the installer reports
- Recording what the fresh session resolved — the location found, or a plain statement that it was not found — on both success and failure
- A failing verification message that states the configuration change made, where the client was placed, what the fresh session resolved and a concrete next step
- Consistency between the verification verdict and whether the run reports a successful installation
- Preserving the existing placement, the single application of the configuration change, and idempotence of a repeat run
- Repository checks that exercise a slow-answering and a never-answering shell and fail on a misjudged verdict
- Changing the interactive terminal client's screen, input handling, live progress or keyboard behaviour
- Changing where the client is installed, or adding further installation modes such as isolated environments or additional package flows
- Changing the engine or its project and version behaviour
- Changing the acquisition of the client release or the version it refers to
- Deleting or relaxing installer checks that are unrelated to the fresh-login-shell verification
- Assigning versions, creating tags or publishing releases
- Adding any automated check whose subject is documentation text

## Risks

- An upper bound that stays short keeps the original defect for slow shells, so the requirement that a shell answering after several seconds is still judged by its own answer must be proven by the repository's checks.
- A shell that does not respond to a polite stop can keep the verification alive past its bound; if the verification and its process are not ended reliably, the bound is not a bound and a hang can be read as a pass.
- If the bound being reached and the shell's own nonzero outcome are not kept distinguishable, the failure message can again describe a timeout for a shell that actually answered.
- Reporting the resolved location on every run can conflict with the existing quiet success path and accidentally change the placement or reapply the configuration change, breaking idempotence.
- Checks that need a real login shell can be non-deterministic in constrained environments; a flaky check would either hide the defect or make the suite fail for the wrong reason.
- An existing check of the same behaviour may be rewritten while fixing this, which risks weakening it; review must confirm no check was deleted, skipped or relaxed.
- Documentation edits made alongside the change could attract an automated documentation check, which the project forbids; such a check is a defect, not an improvement.
- The requirement set was rewritten after a failed run of the same installer verification, so a solution that satisfies only the newly emphasised points while leaving the bound race in place would miss the goal.

## Open Questions

- None.

## Assumptions

- The fresh login shell is the newly started login shell the installer already uses to confirm that the installed client is reachable from a new terminal; the task changes how that shell's answer is awaited and reported, not what is installed.
- The installation location, the configuration change that makes the client reachable from a new terminal, and the acquisition of the client release remain as they are; only the verification and its reporting change.
- The upper bound is generous enough that a shell answering after several seconds still yields a verdict from its own answer; the concrete value is an implementation decision and is not stated in documentation.
- A slow-answering and a never-answering shell are produced within the repository's own checks by making a real login shell delay or stay silent, so the checks exercise a real process and not a stand-in for the verification.
- Where the rules of the verdict appear to conflict, the shell's own answer wins: only an explicit report from the shell decides, and the bound can only ever produce a failure.
- The installer's human-readable messages are judged by reading them; their correctness is not established by an automated check.
- The interactive terminal client surface is untouched by this task, so the work is proven by the repository's own checks.

## Related Documents

- README.md
- CHANGELOG.md
- AGENTS.md
- FORGEL.md
- docs/engine-contract.md

## Revision History

- 1.0.0 — Initial specification for the client installer's fresh-login-shell verification.
- 1.1.0 — Rewritten after the respec issue: the constraint that named another repository as out of bounds was removed; every requirement and acceptance criterion was split into individual statements and grouped into four work packages so each index appears once and no package carries more than four acceptance criteria.
- 1.2.0 — Each work package now carries its title explicitly.


## Summary

Addressed the only remaining review defect: the test `test_a_failure_names_the_change_the_placement_and_the_next_step` was previously dropped from `tests/test_install_fresh_shell_answer.py`, which the reviewer recorded as an unjustified test removal. That check is restored under its original name, in the file's established style: it runs the real `install.sh` against the local source, starts the real login shell `/bin/sh`, and drives the shell to end inside the bound without resolving the client (`exit 3` in the shell's own startup file). It then asserts on the installer's own output that the failure names the configuration change it made and the profile it edited, the placement prefix and the launcher path, what the fresh session resolved (`the fresh login shell did not find forgel-code on its PATH` and `forgel-code resolves to: <not found>`), and a concrete next step (checking that the shell reads the profile, then opening a new terminal and running `forgel-code`) — and that no success statement is printed. Its subject is the installer's output, never documentation text, so the project rule against documentation checks is honoured. No other check was changed, deleted, skipped or weakened; the rest of the installer verification work (bounded wait on the shell's own answer, timeout vs. the shell's own nonzero outcome, resolved-location recording on both paths, and the preserved placement and idempotent configuration change) was already in place from the earlier attempts and is unchanged. Tests: the task's own check file passes (7 tests) and the related installer check files pass (100 tests across test_install, test_install_timeout_verdict, test_install_acquisition, test_install_engine, test_check_cleanup).

## Files Changed

- `tests/test_install_fresh_shell_answer.py`

## Commands

- `["python3", "-m", "unittest", "tests.test_install_fresh_shell_answer", "-v"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_install_fresh_shell_answer.FreshShellAnswerTest.test_a_shell_that_never_answers_fails_at_the_bound", "tests.test_install_fresh_shell_answer.FreshShellAnswerTest.test_an_answer_naming_another_location_is_a_failure", "tests.test_install_fresh_shell_answer.FreshShellAnswerTest.test_a_clean_exit_without_a_resolution_is_not_a_pass"]` → exit 1
- `["python3", "-m", "unittest", "tests.test_install", "tests.test_install_timeout_verdict", "tests.test_check_cleanup"]` → exit 0
- `["grep", "-n", "-m", "40", "^### \\|^## ", "CHANGELOG.md"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_install_fresh_shell_answer", "-v"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_install_fresh_shell_answer"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_install_fresh_shell_answer"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_install_fresh_shell_answer", "-v"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_install", "tests.test_install_timeout_verdict", "tests.test_install_acquisition", "tests.test_install_engine", "tests.test_check_cleanup", "tests.test_install_fresh_shell_answer"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_install_fresh_shell_answer", "-v"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_install_fresh_shell_answer"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_install_fresh_shell_answer", "-v"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_install", "tests.test_install_timeout_verdict", "tests.test_install_acquisition", "tests.test_install_engine", "tests.test_check_cleanup"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_install_fresh_shell_answer"]` → exit 0

## Final Test Output

```
.......
----------------------------------------------------------------------
Ran 7 tests in 25.011s

OK

```

## Actions

- read_file: tests/test_install_fresh_shell_answer.py — Inspect the test file involved in the review defect.
- read_file: install.sh — Inspect the installer verification implementation.
- search_files: test_a_failure_names_the_change_the_placement_and_the_next_step @ . — Locate the removed test name across the tree.
- read_file: tests/test_install_timeout_verdict.py — Check the sibling check file for the removed test and its style.
- search_files: class _Installation|def _run|def _marker_count|FORGEL_CODE_PROFILE|def _shell_quote|CHECK_PREFIX = @ tests/test_install.py — Check the shared installation helper's environment defaults before adding the restored test.
- edit_file: tests/test_install_fresh_shell_answer.py — Restore the check the reviewer flagged as removed without justification.
- run: ['python3', '-m', 'unittest', 'tests.test_install_fresh_shell_answer', '-v'] — Run the task's own checks after restoring the removed test.
- run: ['python3', '-m', 'unittest', 'tests.test_install', 'tests.test_install_timeout_verdict', 'tests.test_install_acquisition', 'tests.test_install_engine', 'tests.test_check_cleanup'] — Confirm the related installer checks still pass with the restored test in place.
