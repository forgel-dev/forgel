# Release audit 20261218100105763080_on-control-extraction-carry-the-e2e-launch-decla

- Round: 1
- Verdict: fail
- At: 2026-12-18T11:52:52+00:00

## Release scope

The whole recorded request.

## Summary

The audited release moves the e2e launch declaration into the acceptance repository and makes the QA stage read it from there. The delivered change set covers the launch-declaration work (adopt.py, e2e_layout.py, environment.py, task_qa.py, docs, plus control e2e scenarios and unit tests) and the program e2e commands ran green. However the unit suite the runtime ran for this audit exits nonzero: the container project tests error out because the QA stage now demands an environment.yaml in the acceptance repository that existing projects do not have, so QA fails for a project that previously ran. That regression blocks the release.

## Findings

- [critical] [code_defect] main: The unit suite fails: the QA stage now hard-requires an e2e launch declaration in the acceptance repository, so existing container projects without that file error out during stage_qa. — Keep the moved declaration requirement, but make the QA stage tolerate a project whose acceptance repository declares no e2e runs (or derive the declaration when absent) so existing projects keep passing QA.
