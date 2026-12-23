# Release audit 20261222181351284924_release-auditor-task-reviewer-release-train-prer

- Round: 2
- Verdict: fail
- At: 2026-12-23T11:34:03+00:00

## Release scope

The whole recorded request.

## Summary

The release delivers what it asks for: the release auditor, task reviewer, release train's delegated reviewer subagent, prerelease finalizer, adoption, repository-init, dependency, watchdog judge, selection agent, quality check and completeness decision all declare their stage-only actions natively, execute structured calls with results fed back, refuse action syntax / tool markup / fixed JSON while native calls are available and re-ask without a counter, and keep the plain-text path for a model service without native support. Existing native paths of the coding agent, controller and chat agent are untouched and asserted. The real run is recorded in docs/native-tools-real-run.md (accepted by the review of the real-run task by reading the record), and the declared e2e scenario converted_roles_native_tools drives all eleven roles through their real engine entries against the deterministic stand-in for the external model service, repeated in another order from fresh state, with unit tests proving a removed declaration or an accepted text answer turns it red. The audit's own unit suites (both repositories) and all eight program e2e commands exited 0, and every check of run_planner_gates_native_e2e.py reported True.

One blocking regression was introduced by the adoption/repository-init/dependency task: the dependency scout's model interaction is no longer wrapped in an activity action, so the recorded/live activity entry for the dependency role during planning silently disappeared while the code still imports the activity module. That is a user-visible regression of existing behaviour (live progress of each stage's actual actions) and is returned to that task for rework. The remaining findings are minor and advisory: a documentation overstatement in the live-run record, an incomplete driver list in tests/e2e/README.md, two weak assertions in the daemon request-failure tests, and a latent wording coupling in the selection e2e check.

## Findings

- [major] [code_defect] main: The adoption/repository-init/dependency conversion dropped the dependency scout's activity record: investigate() in src/forgel/dependencies.py no longer wraps its model interaction in activity.action(...), so the 'decide the external dependencies' activity entry is silently gone. — Record the dependency scout's decision step as an activity entry again, for both the native and the text path.
- [minor] [code_defect] main: docs/native-tools-real-run.md states the live harness 'records every model reply', but the harness keeps only per-role counters and tool-call names. — Reword the record to describe what the harness actually reports (structured call names observed per role, offered tools, reply classification counts).
- [minor] [code_defect] main: tests/e2e/README.md still enumerates its drivers with a fixed count and does not list the new live-run driver added to the same folder. — Add the live-run driver to the driver list (and its count) and name the selection agent in the run_planner_gates_native_e2e.py bullet.
- [minor] [code_defect] main: Two assertions in tests/test_daemon_request_failures.py give a weak regression signal for the daemon request-failure repair of the unit-suite task. — Treat a read timeout or closed connection as 'no outcome' so the tests fail fast with their intended message, and assert the tracking failure was attempted and logged.
- [minor] [code_defect] main: The selection e2e check couples the fixed-JSON re-ask wording to the tool-call-markup re-ask request. — Limit the fixed-answer phrase loop to the requests that follow a fixed-format reply and assert the markup re-ask separately, as the other converted-role checks do.

## Audit verdict gate

- Decision: agree
- Reason: The fail verdict is justified: the diff removes the dependency scout's activity.action wrapper in dependencies.py without replacement, a supported blocking regression, and the minor findings are also grounded in the change set.
- Re-asks: 1

### Gate errors named on a re-ask

- Return 1 (returned fail): The audit result contradicts the recorded evidence.
  - the audit findings cannot be acted on: finding 1: the audit chose rework for a task that is not part of the release: '0'; release tasks: 20261222184152_move-the-adoption-repository-init-and-de, 20261222184152_move-the-quality-check-and-completeness-, 20261222184152_move-the-release-auditor-onto-native-too, 20261222184152_move-the-release-train-and-prerelease-ro, 20261222184152_move-the-task-reviewer-onto-native-tool-, 20261222184152_move-the-watchdog-judge-and-selection-ag, 20261222184152_prove-in-a-real-run-and-an-end-to-end-ch, 20261223000055_make-the-engine-unit-suite-green-for-thi
