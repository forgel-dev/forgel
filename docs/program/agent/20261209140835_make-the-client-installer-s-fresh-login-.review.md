# Task Review: Make the client installer's fresh-login-shell check wait for and report the shell's own answer

- Task: `20261209140835_make-the-client-installer-s-fresh-login-`
- Project: `forgel-1d2bf685`
- Verdict: **PASS**
- Finished: 2026-12-09T15:21:28+00:00

## Summary

The attributed change keeps the installer's existing bounded, wait-for-the-shell verification mechanics and completes them with the reporting the requirements ask for: the fresh-login-shell verdict is taken from the shell's own answer, reaching the bound reports that the shell did not answer in a message clearly distinct from a shell that exited with its own nonzero status, every passing and failing run states the location the fresh session resolved (or that it found nothing), a failing run names the configuration change, where the client was placed, what the fresh session resolved and a concrete next step, and the success statement is printed only after the verification has passed. Placement, the single PATH block and repeat-run idempotence are unchanged; the new checks drive the real install.sh against a real /bin/sh login shell whose startup file makes it answer after several seconds, stay silent or exit with its own status, so no simulated or pre-computed answer stands in for the shell; README and CHANGELOG describe the new behaviour only, without the bound or other volatile details, and no existing check was deleted, skipped or relaxed and no check has documentation text as its subject. QA reports the suite and task command passing, and the diff is internally consistent with no unrelated or temporary files.

## Requirements

- FR-1: the verification waits for the shell to finish answering and takes the verdict from that answer, so a shell needing several seconds is judged by its own answer.: pass — The installer starts the login shell under a bounded wait and the check is timed by the installer itself; the new check proves a real /bin/sh whose startup file sleeps several seconds still passes on the location it reported, before its bound.
- FR-2: the verdict is decided only by what the fresh login shell reports — pass when it resolves the installed client, fail when it reports it does not.: pass — Passing path requires the shell's reported location to be the launcher just written; any other reported location or missing report fails. The checks cover the resolving and non-resolving cases.
- FR-3: reaching the upper bound is always a failure accompanied by a message that the shell did not answer, never a pass and never silence.: pass — The bound outcome is a failure; the report now says explicitly that the fresh login shell did not answer and that the check was stopped after the limit. The silent-shell check asserts a non-zero result with that message.
- FR-4: a shell ending inside the bound with its own nonzero outcome is reported as that step's own outcome, distinguishable from the bound being reached.: pass — The nonzero case reports 'exited with status N', while the bound case reports that the shell did not answer and that the check was stopped; the two messages differ and the checks assert the distinction.
- FR-5: every run records what the fresh session resolved — the found location or a plain statement that it was not found — on passing and failing runs.: pass — The passing path prints the resolved launcher location, and the failure report adds the resolved location or the plain not-found statement; the checks assert both records.
- FR-6: a failing verification states the configuration change made, where the client was placed, what the fresh session resolved and a concrete next step.: pass — The failure report now prints the PATH-block change with the edited profile, the placement prefix and launcher, the resolved location or not-found statement, and an actionable next step with a recovery route.
- FR-7: a run whose verification failed never reports a successful installation; a passing run reports success.: pass — The success statement is emitted only after add_path (which performs the verification) succeeds; a failing check returns before it, and the checks assert the success statement is absent on failure and present on success.
- FR-8: existing installation behaviour is kept — same placement, configuration change applied exactly once, repeated run changes nothing else.: pass — Placement, block writing and the guarded case-based PATH block are untouched; the change only reorders reporting and gates the success line, and the checks cover a repeated run leaving the rest of the profile as it was.
- FR-9: the repository's check suite finishes with no failures, no existing check deleted, skipped or weakened, and no check whose subject is documentation text.: pass — QA reports the suite and task command passing; no test removals were detected, no pre-existing check file is in the attributed diff, and the new check's subject is install.sh behaviour, not documentation.
- FR-10: the repository's checks exercise the verification with a slow-answering and a never-answering fresh login shell, and fail when a non-answering shell would pass or the reported verdict does not follow the shell's answer.: pass — The new check drives the real install.sh with a real /bin/sh whose startup file makes it sleep for several seconds, stay silent, or exit with its own status, and asserts the resulting verdict, the resolved record and the absence of a timeout message for an answering shell; a pass for a silent shell or a verdict not matching the shell's answer would fail those assertions.
- AC-6 (review-only): on a failing verification the installer's output names the configuration change, the placement, what the fresh session resolved and a concrete next step.: pass — Read from verification_failure: it prints the added PATH block in the named profile, the placement prefix and launcher, the resolved location or a not-found statement, and a next step including checking the profile and the uninstall/reinstall fallback.
- Documentation constraint: documentation describes behaviour only and not volatile details such as the bound.: pass — README and CHANGELOG describe waiting for the shell's answer, the bound as a failure of no answer, and the reported information, without stating the bound value or other volatile runtime details.

## Blocking

- none

## Test Removals

- none


