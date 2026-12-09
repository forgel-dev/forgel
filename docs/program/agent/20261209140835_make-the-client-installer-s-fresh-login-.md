# Agent Run: Make the client installer's fresh-login-shell check wait for and report the shell's own answer

- Task: `20261209140835_make-the-client-installer-s-fresh-login-`
- Status: `done`
- Repository: `code`
- Steps: 46
- Finished: 2026-12-09T15:03:00+00:00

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
- The installer already waited for the login shell it started and bounded that wait with its watchdog and its own measured time (work carried over from the superseded task); this attempt kept that behaviour and added the reporting of the bound, the resolved location, the next step, the success statement and the checks that prove the waiting with a real slow shell.
- The success statement is emitted at the end of the client stage, so a passing verification always reports success even if a later engine step fails, and a failing verification never reaches it.
- The pre-verification placement lines were reworded to 'Client files placed in ...' and 'Launcher placed at ...' so that no run states a successful installation before the check; the failure report still names the placement. No existing check asserted the old wording.
- The short bound used by the never-answering scenario is a test-only configuration of the existing documented variable; the product default was left as it was.
- A login shell that resolves the launcher but exits nonzero still fails: the check requires both the shell's own success and its reported location, which is the behaviour the existing checks already asserted.

## Test Removals

- none

## Context

- Window limit: 1000000 tokens (usable 800000)
- Sessions: 1
- Handoffs: 0
- Model calls: 46
- Estimated input tokens (all calls): 3207284
- Provider input/output tokens: 4312897 / 41439
- Provider cache hit/miss tokens: 4230656 / 82241
- Estimated prompt at the end: 86987 tokens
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

Made the client installer's fresh-login-shell verification report the answer of the shell it started, bounded, and proved it with a real slow-answering and a never-answering login shell.

What the installer now does (install.sh):
- Reaching the verification's upper bound is reported as a shell that did not answer ("the fresh login shell did not answer; the check was stopped after Ns and a stopped check is a failure"), never as a pass and never as silence.
- A shell that ends inside the bound with its own nonzero outcome is still reported as "the fresh login shell exited with status N", which can no longer be confused with the bound being reached.
- The failure report is complete for the owner: the configuration change it made, the login shell, the profile file, where the client was placed and the launcher, the exact block written, what the fresh login shell resolved (the location, or a plain statement that it found nothing), the PATH that shell saw and a concrete next step.
- Every run states what the fresh session resolved on both paths: the passing path already reported the resolved location; the failing path now states either the resolved location or that nothing was found.
- A run reports success only after the check passed: "Forgel Code is installed." is printed at the end of the client stage and no failing run can reach it. The placement lines were reworded neutrally ("Client files placed in ...", "Launcher placed at ...") so no run states a successful installation before the check.
- The waiting behaviour and the timed, watchdog-bounded check already present in the installer were kept unchanged, together with placement, the single PATH block and repeat-run idempotence; the header and README now describe the behaviour (no bounds or timings).

Checks added (tests/test_install_fresh_shell_answer.py, real install.sh runs with real shell processes): a shell answering only after four seconds passes on its own answer with no timeout message and states success; a shell ending inside the bound with its own status 3 fails reporting "exited with status 3" and not a timeout; a shell that never answers ends at the bound with a failure saying it did not answer, leaves no process and no private directory; a shell resolving another location and a shell exiting cleanly without a resolution both fail; a failing report names the change, the placement and the next step. To prove these checks bite, the verdict condition was temporarily mutated to accept a non-answering shell and to ignore the location the shell named: three of the new checks failed, and the original condition was restored (the file was verified back to its pre-mutation digest).

Verification run: the new module passes (6 tests), and the existing installer modules tests.test_install, tests.test_install_timeout_verdict and tests.test_check_cleanup pass unchanged (62 tests).

## Files Changed

- `CHANGELOG.md`
- `README.md`
- `install.sh`
- `tests/test_install_fresh_shell_answer.py`

## Commands

- `["python3", "-m", "unittest", "tests.test_install_fresh_shell_answer", "-v"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_install_fresh_shell_answer.FreshShellAnswerTest.test_a_shell_that_never_answers_fails_at_the_bound", "tests.test_install_fresh_shell_answer.FreshShellAnswerTest.test_an_answer_naming_another_location_is_a_failure", "tests.test_install_fresh_shell_answer.FreshShellAnswerTest.test_a_clean_exit_without_a_resolution_is_not_a_pass"]` → exit 1
- `["python3", "-m", "unittest", "tests.test_install", "tests.test_install_timeout_verdict", "tests.test_check_cleanup"]` → exit 0
- `["grep", "-n", "-m", "40", "^### \\|^## ", "CHANGELOG.md"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_install_fresh_shell_answer", "-v"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_install_fresh_shell_answer"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_install_fresh_shell_answer"]` → exit 0

## Final Test Output

```
......
----------------------------------------------------------------------
Ran 6 tests in 21.018s

OK

```

## Actions

- read_file: install.sh
- read_file: tests/test_install_timeout_verdict.py
- read_file: install.sh
- read_file: tests/test_install.py
- search_files: FORGEL_CODE_TIMEOUT|stopped after|did not answer|slow|never answer @ tests
- read_file: tests/test_install.py
- read_file: tests/test_install.py
- search_files: Installed into|is installed|Launcher:|resolves to|Fresh login shell check|PATH block written @ .
- search_files: result.stdout\)|stdout.splitlines|assertEqual\(result.stdout|assertEqual\(\s*result\.stdout @ tests
- read_files: 2 file(s)
- bash: set -u
BASE=$(mktemp -d /tmp/forgel-exp-XXXXXX)
HOME_DIR=$BASE/home; mkdir -p "$HOME_DIR"
PREFIX=$BASE/prefix; BIN=$BASE/bin
mkdir -p "$BASE/stubs"
printf '#!/bin/sh\nsleep 4\nprintf "forgel-fresh-path=%%s\\n" "/usr/bin:/bin"\nprintf "forgel-fresh-resolved=%%s\\n" "%s"\nexit 0\n' "$BIN/forgel-code" > "$BASE/stubs/bash"
chmod 755 "$BASE/stubs/bash"
cd /Users/okalistratov/Documents/sites/code
START=$(date +%s)
env -u FORGEL_ENGINE -u FORGEL_ENGINE_SOURCE HOME="$HOME_DIR" SHELL="$BASE/stubs/bash" FORGEL_CODE_SOURCE=/Users/okalistratov/Documents/sites/code FORGEL_CODE_HOME="$PREFIX" FORGEL_CODE_BIN="$BIN" FORGEL_CODE_PROFILE="$HOME_DIR/.profile" TMPDIR="$BASE/tmp" sh install.sh --client-only
echo "EXIT=$? elapsed=$(( $(date +%s) - START ))s"
rm -rf "$BASE" — Probe whether the current installer waits for a slow login shell
- bash: pwd — Check the sandbox working directory
- run: ['sh', '-c', 'set -u; BASE=$(mktemp -d /tmp/forgel-exp-XXXXXX); HOME_DIR=$BASE/home; mkdir -p "$HOME_DIR"; PREFIX=$BASE/prefix; BIN=$BASE/bin; mkdir -p "$BASE/stubs"; printf \'#!/bin/sh\\nsleep 4\\nprintf "forgel-fresh-path=%%s\\\\n" "/usr/bin:/bin"\\nprintf "forgel-fresh-resolved=%%s\\\\n" "%s"\\nexit 0\\n\' "$BIN/forgel-code" > "$BASE/stubs/bash"; chmod 755 "$BASE/stubs/bash"; START=$(date +%s); env -u FORGEL_ENGINE -u FORGEL_ENGINE_SOURCE HOME="$HOME_DIR" SHELL="$BASE/stubs/bash" FORGEL_CODE_SOURCE="$PWD" FORGEL_CODE_HOME="$PREFIX" FORGEL_CODE_BIN="$BIN" FORGEL_CODE_PROFILE="$HOME_DIR/.profile" TMPDIR="$BASE/tmp" sh install.sh --client-only; echo "EXIT=$? elapsed=$(( $(date +%s) - START ))s"; rm -rf "$BASE"'] — Probe whether the current installer waits for a slow login shell
- search_files: fresh login shell|login shell|PATH block @ README.md
- read_file: README.md
- edit_file: install.sh — State the new verdict and reporting behaviour in the installer header
- edit_file: install.sh — Report the bound as a shell that did not answer and complete the failure message
- search_files: timed-out or signalled|check that|did not answer @ .
- read_file: install.sh
- edit_file: install.sh — State success only after the fresh-shell check has passed
- edit_file: install.sh — State success only after the fresh-shell check has passed
- edit_file: install.sh — Keep placement output neutral so only a passed check reports success
- edit_file: install.sh — Keep placement output neutral so only a passed check reports success
- read_file: install.sh
- write_file: tests/test_install_fresh_shell_answer.py — Add the repository checks for a slow-answering and a never-answering login shell
- run: ['python3', '-m', 'unittest', 'tests.test_install_fresh_shell_answer', '-v'] — Run the new fresh-login-shell checks
- edit_file: install.sh — Mutate the verdict to confirm the new checks fail on a misjudged answer
- run: ['python3', '-m', 'unittest', 'tests.test_install_fresh_shell_answer.FreshShellAnswerTest.test_a_shell_that_never_answers_fails_at_the_bound', 'tests.test_install_fresh_shell_answer.FreshShellAnswerTest.test_an_answer_naming_another_location_is_a_failure', 'tests.test_install_fresh_shell_answer.FreshShellAnswerTest.test_a_clean_exit_without_a_resolution_is_not_a_pass'] — Confirm the new checks fail when the verdict ignores the shell's answer
- edit_file: install.sh — Restore the true verdict condition after the mutation experiment
- edit_file: install.sh — Describe the verdict-from-the-answer behaviour at the check itself
- edit_file: install.sh — Describe the verdict-from-the-answer behaviour at the check itself
- edit_file: README.md — Keep the user documentation matching the installer's behaviour
- run: ['python3', '-m', 'unittest', 'tests.test_install', 'tests.test_install_timeout_verdict', 'tests.test_check_cleanup'] — Check the existing installer checks against the new reporting
- read_file: CHANGELOG.md
- run: ['grep', '-n', '-m', '40', '^### \\|^## ', 'CHANGELOG.md'] — See the changelog section conventions
- read_file: CHANGELOG.md
- edit_file: CHANGELOG.md — Record the installer fix in the unreleased changelog
- edit_file: CHANGELOG.md — Record the installer fix in the unreleased changelog
- read_file: install.sh
- run: ['python3', '-m', 'unittest', 'tests.test_install_fresh_shell_answer', '-v'] — Final run of the task's own checks after all edits
- read_file: tests/test_install_fresh_shell_answer.py
- edit_file: tests/test_install_fresh_shell_answer.py — Keep the module constants consistent
- edit_file: tests/test_install_fresh_shell_answer.py — Replace the module helper with a constant template
- edit_file: tests/test_install_fresh_shell_answer.py — Use the constant template in place of the removed helper
- run: ['python3', '-m', 'unittest', 'tests.test_install_fresh_shell_answer'] — Re-run the task checks after the tidy-up
- read_file: install.sh
