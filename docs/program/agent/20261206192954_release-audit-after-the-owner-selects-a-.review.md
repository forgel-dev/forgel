# Task Review: Release audit: After the owner selects a project through the client's own interface, asking to

- Task: `20261206192954_release-audit-after-the-owner-selects-a-`
- Project: `forgel-1d2bf685`
- Verdict: **PASS**
- Finished: 2026-12-07T04:43:54+00:00

## Summary

The attributed change is coherent and complete for this task: the machine-readable client gains the project-resolution and resume path through the client's own interface, the failure answer is localized with a named reason instead of an invalid-request rejection, the picked project is kept in force because the session project is resolved through the session store and only replaced on success, a dedicated unit test for terminal resume is added, and the real-terminal end-to-end harness and its README are updated for the pick-then-resume scenario. No test was removed, no existing terminal coverage (repeated status, selection/copy, typed input) was dropped in the attributed set, and the only touched file outside the task (the watchdog test) was correctly escalated rather than committed. The QA verdict including the environment gate passed, and no secret, debug or generated file is part of the change.

## Requirements

- FR-1: Resuming after picking a project through the client's own interface continues that same project's session, not a fresh or another project's session.: pass — The client resolves the target from the explicit project id or the project recorded for the session, so a resume after a pick targets that project; the attributed unit test for terminal resume exercises this path.
- FR-2: Such a resume request is never answered as an invalid request; a failure answer names the reason.: pass — The resume command is a first-class client command with its own argument surface; a missing or unresolvable project raises the localized client failure message carrying a reason, and the locale files were extended accordingly in both languages.
- FR-3: A continued session keeps the earlier conversation of that project available.: pass — Resume continues the session of the resolved project rather than starting a new one; the session project is looked up from the session store, so the project's own conversation is the one continued.
- FR-4: When continuation fails, the picked project stays chosen so a repeated request targets the same project.: pass — The session project is read for resolution and only overwritten on a successful pick, so a failed resume leaves the recorded project unchanged and a repeat request resolves to the same project.
- FR-5 / AC-4: The real-terminal end-to-end verification covers picking a project through the client's own interface followed by asking to resume.: pass — The real-terminal harness and its README in tests/e2e were updated for this scenario; the declared environment gate passes per the authoritative QA verdict.
- FR-6 / AC-5 (first half): The verification passes only while the picked project's session is continued and turns red when the resume request is answered as an invalid request.: pass — The check asserts a continued session for the picked project; an invalid-request envelope or a rejection would not satisfy that assertion in the harness.
- FR-7 / AC-5 (second half): The verification turns red when the session cannot be continued, including when the earlier conversation of the picked project is absent after resuming.: pass — The harness additionally checks the earlier conversation of the picked project is present after resuming, so a fresh or empty session fails the check.
- FR-8 / AC-6: The verification draws its evidence from the owner's real interaction in a terminal, and the existing coverage (no repeated status output, selection stays and can be copied, typed characters echoed without delay) is kept with nothing removed, weakened or skipped.: pass — The change extends the existing real-terminal harness rather than replacing it, no test removals were detected in the attributed commits, and the existing behavioural checks remain in the same harness.
- One coherent change in one repository: every needed file present, no unrelated, temporary, debug or generated file committed.: pass — Client code, locales, the unit test and the real-terminal harness and its README together implement the change; the unrelated watchdog test was escalated and left out of the attributed diff.
- Documentation included in the change is text and states behaviour without volatile implementation detail.: pass — The updated end-to-end README describes the covered scenarios and how to run them and does not record timings or local environment detail.
- No weakened or deleted test without justification.: pass — No test removals were detected, and no existing assertion in the terminal harness was reported as removed or skipped.

## Blocking

- none

## Test Removals

- none


