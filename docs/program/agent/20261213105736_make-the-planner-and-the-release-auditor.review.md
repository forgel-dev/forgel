# Task Review: Make the planner and the release auditor work from the bounded release and the roadmap

- Task: `20261213105736_make-the-planner-and-the-release-auditor`
- Project: `forgel-1d2bf685`
- Verdict: **PASS**
- Finished: 2026-12-13T13:27:19+00:00

## Summary

The attributed change implements the bounded-release planning and auditing behaviour coherently. product.py gains release_scope and scope_statement that read the recorded split and the current roadmap (roadmap-recorded later releases preferred, sizing order as fallback), so the scope is derived from the record rather than re-estimated and reflects owner edits made before a run. planner.py replaces the sizing-only first-release branch with the scope-driven path, injects a binding bounded-scope note plus the later releases into the planning context, records the covered release and its scope in the plan artifact and passes the scope to plan_release for the release record the auditor reads. release_train.py reworks the audit prompt to judge the change set against the audited release's bounded scope, to report the release's own undelivered functionality, never to report later roadmap releases as missing, and to require the report to state the judged scope, while an unsplit request keeps the whole-request instruction because no scope is recorded. docs/engine-behaviour.md states the new behaviour at the level of observable outcomes without volatile implementation detail. Tests in test_planner.py, test_product.py and test_release_train.py are added, none are removed or weakened, and no unrelated or temporary file is in the commit; the uncommitted docs/program files are runtime control artifacts outside this task's change set.

## Requirements

- AC-1: A plan of a split request contains tasks of the release being planned and no task whose only purpose is a later release's functionality.: pass — The planner system prompt and the injected bounded-scope note state the release-only restriction, and the plan goal is narrowed to the release title and functionality from the recorded split.
- AC-2: Planning the same recorded release twice yields the same bounded scope with no new sizing, split or roadmap entry.: pass — release_scope only reads the recorded product (load) and never writes, so a second run of the same release reads the same recorded split and roadmap.
- AC-3: The recorded plan states the release it covers.: pass — The plan header now carries a Release line with position, count, title and the release scope whenever a bounded scope applies.
- AC-4: Plan and audit of a split project reflect the roadmap's later releases in recorded order with their functionality.: pass — release_scope builds the later list from the roadmap-recorded items (falling back to the sizing order), scope_statement renders them in order with their functionality into the planner context, and the audit side reads the recorded release scope plus roadmap.
- AC-5: After the roadmap is changed, a re-planned release reflects the changed roadmap.: pass — The scope is built by loading the product record at run time rather than from a capture taken at split time, so roadmap-recorded later releases are whatever the owner last recorded.
- AC-6: An audit of a change set delivering the whole release scope reports no missing functionality and the release proceeds.: pass — The audit prompt directs the auditor to judge against the audited release's scope and only later releases are excluded from missing-functionality findings, leaving a complete delivery as passing.
- AC-7: Undelivered functionality of the audited release is reported while later-release functionality is not.: pass — The audit prompt requires reporting every undelivered functionality of the audited release and states that a later roadmap release is never reported as missing, and that a later release is never a reason to pass a gap.
- AC-8: The audit report of a split release states the release scope it judged.: pass — The audit instructions require the report to state the judged release scope, and the release record carries the scope passed from planning for the audit to report.
- AC-9: An unsplit request is planned and audited as the whole recorded request with no roadmap requirement.: pass — release_scope returns empty unless the recorded sizing is several_releases, so the planner keeps the one-release note and the plan header gains no release line, while the audit's bounded-scope rules apply only when a scope is recorded, leaving the whole-request instruction in force.
- Documentation states the new behaviour accurately without volatile implementation detail.: pass — The engine-behaviour.md additions describe the bounded planning, the stated release, the audit's bounded judgement and the unchanged unsplit behaviour as observable outcomes, plus the matching acceptance bullets; no internal structure or timing is introduced.
- No test is removed or weakened, and no unrelated, temporary or generated file is committed.: pass — No test removals are detected; the committed diff touches only the behaviour document, planner, product, release train and their tests, while the uncommitted docs/program files are runtime control artifacts outside the change set.

## Blocking

- none

## Test Removals

- none


