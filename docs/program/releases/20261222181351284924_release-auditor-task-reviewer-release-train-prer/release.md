# Release 20261222181351284924_release-auditor-task-reviewer-release-train-prer

- Project: `forgel-1d2bf685`
- Request: Native tool calling for the remaining model-using roles with a real-run regression check
- Class: minor
- Status: released
- Finalized: 2026-12-23T12:42:35+00:00

## Repositories

| Repository | Preset | Base | Version | Tag | Commit | GitHub release | Detail |
|---|---|---|---|---|---|---|---|
| `main` | python | 0.16.0 | 0.17.0 | v0.17.0 | 7e72626e5c810685c890d765cf0277e5200acba5 | https://github.com/forgel-dev/forgel/releases/tag/v0.17.0 | — |

## Release audit

- Verdict: pass
- Summary: Release 20261222181351284924 (native tool calling for the remaining model-using roles with a real-run regression check) is complete and verified. All eleven roles named in the release request (release auditor, task reviewer, release train, prerelease, adoption, repository-init, dependency, watchdog judge, selection agent, quality check, completeness decision) have native declarations and structured execution with the JSON/text fallback kept, each bounded to its own stage, with no retry cap, and the coding agent, controller and chat agent native paths untouched (covered by the ExistingNativeRolesUnchangedTest modules and by the green unit suites). The program e2e run in this audit drove all converted roles through the real engine with native tools offered and refused markup/fixed-JSON answers (run_planner_gates_native_e2e.py, 14 scenarios, exit 0; converted_roles_native_tools facts all True, including the 12 re-asks per role and the text-only path), and the declared red tests (tests/test_converted_roles_native.py) show the check fails on regression. The real-model run is recorded in docs/native-tools-real-run.md and was accepted by review of the text, as the project rules require. The change set audited here is the repair of the round-2 defect: the dependency scout's live activity record, dropped by the native conversion, is restored for both the native and the plain-text decision path by wrapping the model client, and a new unit test pins it; both unit suites and all eight declared program e2e commands exited 0. The change is attributed to task 0, which already owns src/forgel/dependencies.py and tests/test_adoption_init_dependency_native.py, and the internal version 0.17.0-alpha.9 is the runtime-written alpha (no final version present). The coverage matrix was corrected where it was stale (23 dependency tests, regression now repaired instead of open) and one regression row was added. One minor, non-blocking advisory is recorded about the activity record's title field.
- Findings:
- [minor] [code_defect] main: The restored dependency-scout activity record passes the intent title as `target` and omits the `title` the scout's existing action records supply, so the human-readable label of the decision may be empty in the live activity view. — Confirm the live activity view still names the scout's decision when only `target` is supplied; carry the same title if the display relies on it. Non-blocking.
- Gate decision: agree
- Gate reason: The pass is consistent with the recorded evidence: both unit suites and all eight declared e2e commands exited 0, all eleven named roles have native declarations with stage-bounded actions, refusal of markup/fixed JSON without a retry cap, and the text fallback proven by tests and the converted_roles_native_tools scenario (14 scenarios passed), all eight tasks are done with passing reviews, the alpha-only version and the task-0 attribution match the diff, and the single recorded finding is minor, evidence-backed and non-blocking, with every acceptance criterion carrying evidence.
- Gate errors named on a re-ask:
- none

## Final versioning

- Versions finalized: True
- Internal alpha versions replaced by the final version:
- `main:pyproject.toml`: 0.17.0-alpha.9 -> 0.17.0
