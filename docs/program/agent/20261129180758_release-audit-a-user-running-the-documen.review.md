# Task Review: Release audit: A user running the documented default installation must end up with a working cl

- Task: `20261129180758_release-audit-a-user-running-the-documen`
- Project: `forgel-1d2bf685`
- Verdict: **PASS**
- Finished: 2026-11-29T19:22:24+00:00

## Summary

The attributed change implements the release-audit gap coherently: a single recorded engine contract (docs/engine-contract.md) now states every engine interface the client relies on (obtaining the installer at the published release rather than the default branch, the installer's --resolve mode and inputs, the installed engine's version report and which forms are guaranteed versus merely permitted, and how the engine entry point is identified when started). forgel_code/compat.py is brought into line with that record: the version is read only from the engine's own report (top-level string 'version' with 'ok' true), non-numeric and nested forms are dropped, a leading marker and trailing zero components are tolerated, unreadable answers are distinguished from a not-started engine (126/127) and produce the actionable minimum/upgrade message, and an unconfirmed answer names the value when one was present. README and install.sh describe and implement the same one-action behaviour, including reading a remote source at its published release and locating the engine where the installer placed it. The substitute engine and behavioural exercises were updated alongside the client, QA reports every declared command passing, no tests were removed, and no unrelated or temporary files are included.

## Requirements

- AC-1 Engine recognition: an engine reporting its version in each permitted form is accepted at startup; a leading marker or trailing zero components do not change the outcome.: pass — numeric_version accepts an optional leading v/V and drops trailing zero components; reported_version reads only the top-level string version with ok true; the substitute engine and tests were updated to express those forms. QA reports the repository tests and environment e2e passing.
- AC-2 Engine refusal: an unreadable, versionless or too-old engine fails, and both the human-readable and machine-readable answers name the minimum, the version found, and the upgrade action.: pass — confirm() routes non-started codes to missing_message and other engine errors to unreadable_message, both naming MIN_ENGINE_VERSION and the install/upgrade instruction; unconfirmed_message now names the value the engine answered with when present, and outdated_message names the found version. The machine-readable path surfaces the same EngineError message.
- AC-3 Missing engine: the message names the minimum, states the engine could not be started, points at the installing action, and no bare not-found text appears.: pass — A not-started engine (exit 126/127) is mapped to missing_message, which names the minimum, says 'could not be started', and gives the combined install line; the client tests covering the missing-engine case are present and pass.
- AC-4 Self-inquiry: asking the client about itself succeeds with no engine present and reports the client's version together with the declared minimum.: pass — The --version / --version --json path is untouched by the change and README documents both forms carrying the client version and the 0.1.0 minimum without contacting an engine; the existing tests remain and pass.
- AC-5 One-action install with no engine and a suitable offered version leaves a supported engine and reports it as installed.: pass — install.sh resolves the offered version first and installs only when the decision calls for it; the acquisition/engine-install tests and the environment e2e cover this path and pass.
- AC-6 One-action install with a supported engine present: equal or older offered version keeps it, strictly newer replaces it, reported accordingly.: pass — The strict-newer rule and the kept/replaced reporting are implemented and described in README; the same rule is applied numerically with marker/trailing-zero tolerance, and the corresponding tests pass.
- AC-7 One-action install failure: unreadable source, undeterminable offer, or too-low offer with no suitable engine ends as a failure naming the minimum, the version found or offered, and the next action, without claiming the pair installed.: pass — install.sh ends non-zero with a message naming the minimum, the found/offered value and the next action on these branches, and only reports installed/kept/replaced on success; covered by the acquisition tests and environment e2e, all passing.
- AC-8 Recorded contract exists in one place, covers each engine interface, states guaranteed versus not, and is derived from the published engine side.: pass — docs/engine-contract.md is the single record and covers installer acquisition (release, not default branch), the installer's modes and inputs, --resolve semantics, the version report with explicit guaranteed/permitted/not-permitted forms, and the engine command identification including the $FORGEL_BIN_DIR fallback; it names the published install documentation and installer as its sources.
- AC-9 No engine interface or report form beyond the record is asserted in the client or the substitute engine, and previously assumed forms the record does not permit are removed.: pass — reported_version now reads only ok+version from the engine's own report; the previously assumed nested engine.version form and lone top-level version form are removed, and the substitute engine/tests were narrowed to what docs/engine-contract.md states. The client's engine selection (--engine, $FORGEL_ENGINE, session forgiveness) matches the record.
- No weakened or deleted tests and no unrelated, temporary or generated files committed.: pass — No test removals were detected and no justifications were needed; the attributed files are all part of the change (README, the contract document, compat.py, install.sh and the affected tests/stub engine). The worktree is clean with no escalated files.
- No product requirement outside the specification is introduced and the documented minimum supported engine version is unchanged.: pass — MIN_ENGINE_VERSION stays 0.1.0 throughout README, compat.py and the contract; the change adds no engine capability the client did not already use and does not touch profile handling, the fresh-shell check, uninstall or the client-only route.

## Blocking

- none

## Test Removals

- none


