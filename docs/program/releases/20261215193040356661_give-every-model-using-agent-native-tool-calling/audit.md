# Release audit 20261215193040356661_give-every-model-using-agent-native-tool-calling

- Round: 4
- Verdict: pass
- At: 2026-12-17T23:05:37+00:00

## Release scope

The whole recorded request.

## Summary

The audited change set delivers the release's bounded owner request: every model-using role (controlling agent, project chat agent, planner, requirements writer, release auditor, reviewer, quality check, completeness decision) now declares its actions through the provider's native tool-calling capability and executes structured tool calls in returned order, the coding agent's existing behaviour is unchanged, the text answer path remains for model services without tool support, no hard attempt limit or retry counter is introduced, a next-release selection stage (none / single candidate / multi-candidate by dependency, continuation, importance, queue order) is added, roadmap activation consumes the selected item and passes its description to the planner, and planned_version is computed at the start of active work from the latest real version. Unit suite (1781 tests, exit 0) and all program e2e suites (exit 0) are green, and the release-session e2e scenarios for selection and version timing are declared in environment.yaml. One process finding: the change set also carries an unrelated change in the forgel_code repository (live log ordering of pending entries) that belongs to no reviewed release task and is kept and attributed to a new task.

## Findings

- [minor] [process_defect] forgel_code: The change set carries an unrelated change in the forgel_code repository (live log ordering of pending action/activity entries plus a new test module) that belongs to no reviewed task of this release. — Keep the change and record it under a reviewed task of its own so its behaviour is attributed and audited like any other delivered work.
