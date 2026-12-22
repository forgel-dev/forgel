# Release 20261221230435498366_product-agent-planner-requirements-writer-the-pl

- Project: `forgel-1d2bf685`
- Request: Native tool calling for the roles that turn an owner request into work
- Class: minor
- Status: released
- Finalized: 2026-12-22T18:13:39+00:00

## Repositories

| Repository | Preset | Base | Version | Tag | Commit | GitHub release | Detail |
|---|---|---|---|---|---|---|---|
| `main` | python | 0.15.0 | 0.16.0 | v0.16.0 | 76ac1645e1d5d8ff8913b1e66582c86a5b461d38 | https://github.com/forgel-dev/forgel/releases/tag/v0.16.0 | — |

## Release audit

- Verdict: pass
- Summary: The release delivers what its bounded request asks: the product agent, the planner, the requirements writer, the planner gates (release requirements gate and the planner's correction decision) and the audit/review verdict gate (added to scope by the owner's recorded answer to q-f043c429db91) declare their stage-allowed actions through the native tool-calling API and execute structured calls, while the JSON/text path remains for services without tools; the shared owner-question mechanism offers the question action natively to entitled roles only, records the answer and resumes the asking role. No hard limit or retry counter is introduced anywhere in the change set, and the existing native paths of the coding agent, controller and chat agent are untouched. The audited diff (base 0eba758..e006478) closes both gaps left by audit round 2: the requirements writer's declined-question check is now scoped to the asking session instead of blocking every later release goal, and the review verdict gate on a text-only service now obtains the model's judgement through the text gate (with its own ending, evidence-based finding filtering and re-obtained verdict) instead of skipping the model with a deterministic shortcut; the removed deterministic_decision has no remaining caller. It also carries the multi-task release-session rule and the whole-suite unit fixes: both recorded unit commands (engine and client) exit 0 and all eight declared e2e commands, including run_planner_gates_native_e2e.py (three scenarios green, re-ordered repeat equal) and run_release_session_e2e.py (three planned tasks completing through their checks and review), exit 0 in this audit. No requirement of the audited scope is undelivered, no product decision is contradicted (D-085/D-087 no counters; D-122/D-123 e2e and documentation rules; internal alpha version 0.16.0-alpha.14 present, final version absent), and no blocking finding remains. Three minor advisory notes are recorded; the stale "NOT MET end to end" claims in the previous coverage matrix are corrected.
- Findings:
- [minor] [process_defect] main: Task 7's recorded acceptance is broader than the rule the release delivers and tests: it says no task of a multi-task release is ever recorded as failed before its own checks and review, while the delivered rule holds pending only a later plan task whose earlier plan tasks are complete. — Read the coverage row as the later-task rule it delivers; no behaviour change is needed for this release.
- [minor] [code_defect] main: tasks.release_plan_size is added in the audited diff with no caller anywhere in the change set. — Drop the unused helper or use it where the plan size is needed.
- [minor] [process_defect] main: Task 8's recorded change set lists scratch_debug_watchdog.py, a debug scratch file that the project rules exclude from a task change set and that its review summary does not mention. — Keep debug scratch files out of task commits by reverting them at completion; no repository change is required now.
- Gate decision: agree
- Gate reason: The audit's pass is consistent with the recorded evidence: both unit runs and all eight declared e2e commands exited 0, the three minor findings are each supported by the diff and task records (task 7's broader acceptance wording, the unused release_plan_size helper, and the scratch file absent from the diff), the coverage rows give test or end-to-end evidence for every requirement and acceptance criterion of the release, and no blocking finding is recorded.
- Gate errors named on a re-ask:
- none

## Final versioning

- Versions finalized: True
- Internal alpha versions replaced by the final version:
- `main:pyproject.toml`: 0.16.0-alpha.14 -> 0.16.0
