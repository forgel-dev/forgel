# Release audit 20261222181351284924_release-auditor-task-reviewer-release-train-prer

- Round: 1
- Verdict: fail
- At: 2026-12-23T00:00:55+00:00

## Release scope

The whole recorded request.

## Summary

The release delivers what its request names: all eleven remaining model-using roles (release auditor, task reviewer, release train, prerelease, adoption, repository-init, dependency, watchdog judge, selection agent, quality check and completeness decision) work through declared native actions with the JSON/text path kept for services without tool support, each role offers only its stage actions and refuses markup or fixed JSON while native calls are available without adding a counter or limit, and the existing native paths of the coding agent, controller and chat agent stay in force (asserted by ExistingNativeRolesUnchangedTest in two modules). The real-run record docs/native-tools-real-run.md names the structured call observed per role (review-only evidence, as the project rules require) and the declared end-to-end scenario converted_roles_native_tools drives all eleven roles through the real engine, repeated in another order from fresh state, and turns red when a declaration is removed or markup/fixed JSON is accepted. The full declared end-to-end set (8 commands) exited 0 in this audit, including audit_verdict_gate, quality_check_verdict, completeness_decision, selection_declared_action and converted_roles_native_tools. The contradiction findings of the previous audit round (a native-capable model being served by the text path) are resolved in the delivered behaviour: the text path is now reachable only for a service that cannot call declared actions.

The release does not pass audit: the engine repository's unit suite exited 1 in this audit (run_results unit index 1, cwd metaharness), so the release ships with a failing unit test and its repository test gate unverified. Several minor defects in the converted roles are routed back to the tasks that introduced them (a model-supplied "action" argument can override the validated declared action, the dependency scout's planning-stage activity record was dropped, and the release-train subagent's re-ask reminder names a "selection"). The coverage matrix below corrects the task indices of the record's matrix, which pointed at a different task ordering.

## Findings

- [major] [code_defect] main: The engine repository's unit suite exited 1 during this audit, so the release ships with a failing unit test and its repository test gate unverified. — Diagnose the failing test in the engine suite and fix the cause rather than relaxing the test.
- [minor] [code_defect] main: In the repository-init and dependency native dispatch the model-supplied arguments are spread after the validated action name, so an argument named "action" replaces the action that was declared and input-checked. — The executed action must always be the declared action whose required inputs were validated; model arguments may not replace it.
- [minor] [code_defect] main: The reviewer's native inspection dispatch has the same action override: the model's arguments are spread after the validated action name. — The action that runs must always be the declared action whose required inputs were validated.
- [minor] [code_defect] main: The dependency scout's planning-stage activity record was dropped when its decision loop moved to the shared decision runner. — Keep the dependency scout's decision loop inside the same planning-stage activity record it had before.
- [minor] [code_defect] main: The release train's delegated reviewer subagent is re-asked with wording about a "structured selection" instead of a missing structured findings call. — State in the reminder that the reply carried no structured findings call and ask for the findings array through the declared tool.
- [minor] [code_defect] main: Three assertions in the new end-to-end driver and its unit test are looser or more brittle than the checks they are meant to state. — Narrow the aggregate phrase check to the fixed-form turns and assert the markup turn on its own, validate the exact result list before reading individual payloads, and assert the specific rejection the driver defines for an unknown scenario.

## Audit verdict gate

- Decision: agree
- Reason: The fail verdict is justified: the recorded engine unit-suite run exited 1 and the blocking finding carries a usable task action, with the minor findings matching the delivered diff and the coverage evidence aligning with the green e2e results.
