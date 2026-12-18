# Release audit 20261218100105763080_on-control-extraction-carry-the-e2e-launch-decla

- Round: 2
- Verdict: pass
- At: 2026-12-18T14:14:05+00:00

## Release scope

The whole recorded request.

## Summary

The change set delivers the audited release end to end. Control extraction (and acceptance-location creation) now writes the complete e2e launch declaration into the acceptance repository — declared e2e commands with the working repository's PYTHONPATH removed, the named scenarios, the stated e2e requirements and a setup step that installs the engine as an installed version — and narrows only the e2e/e2e_scenarios/e2e_requires keys of the working repository's contract while keeping every other declaration intact; a combined layout keeps its declaration where it is and re-preparation leaves a single declaration. The engine reads that declaration as the sole source when it exists, fails loudly with what must be provided when control was extracted and the declaration is missing or unreadable, and verifies the named installed engine distribution before running the declared commands, in both the task QA path and the release-level run, while all QA stage logic stays in the engine. The unit suite (1840 tests, exit 0) and every declared program e2e command, including the new control_extraction and acceptance_e2e scenarios, ran green for this audit; the earlier container-test failures recorded in the previous coverage table are gone. No recorded product decision is contradicted and no requirement inside the release scope is missing.

## Findings

- [minor] [code_defect] main: write_launch_declaration silently returns without moving the declaration when the acceptance repository already holds an environment.yaml that declares no e2e runs or cannot be parsed, leaving the working repository still declaring e2e until verification later fails. — Treat an acceptance settings file that cannot supply the end-to-end declaration the same way as a missing one, stating what must be provided, instead of leaving the working repository's declaration in place.
