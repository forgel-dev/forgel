# Agent Run: Remove the unstable no_project scenarios from the declared end-to-end set

- Task: `20261216115814_remove-the-unstable-no-project-scenarios`
- Status: `done`
- Repository: `main`
- Steps: 76
- Finished: 2026-12-16T12:07:57+00:00

## Requirements

- see the task specification below

## Acceptance Criteria

- see the task specification below

## Constraints

- see the task specification below

## Assumptions

- The unstable no-project scenarios removed are exactly the two terminal-gate scenarios whose outcome was reported intermittent in recorded runs: project_unfiltered (its three checks failed in the audit of release 20261214184720470682 and passed in other runs) and no_project (two of its checks failed in a recent real-terminal run and passed in the next).
- no_inheritance stays declared because no recent real-terminal run reported its outcome as intermittent; every other previously declared terminal scenario stays declared unchanged.
- The removed scenarios' step code and helpers used only by them belong to the removal; the helper judgements exercised by the pre-existing unit tests of no-project behaviour stay unchanged.
- No end-to-end run belongs to this task; the release audit runs the full declared set once.

## Test Removals

- no_project real-terminal scenario step (tests/e2e/run_client_terminal_e2e.py): removed -> No replacement; per the owner's replan the unstable no-project terminal scenarios are removed from the declared end-to-end set, and the pre-existing unit tests of no-project behaviour stay in place.
- project_unfiltered real-terminal scenario step (tests/e2e/run_client_terminal_e2e.py): removed -> No replacement; its three checks failed in the audit of release 20261214184720470682 and passed in other runs, so the scenario was removed from the declared end-to-end set with its justification written down; the pre-existing unit tests of no-project behaviour stay in place.

## Context

- Window limit: 1000000 tokens (usable 800000)
- Sessions: 1
- Handoffs: 0
- Model calls: 76
- Estimated input tokens (all calls): 27375512
- Provider input/output tokens: 23532202 / 50086
- Provider cache hit/miss tokens: 23087488 / 444714
- Estimated prompt at the end: 569106 tokens
- State: not needed

## Specification (`docs/program/specs/20261216115814_remove-the-unstable-no-project-scenarios.md`)

# Task Spec: Remove the unstable no_project scenarios from the declared end-to-end set

## Document Information

| Field | Value |
|-------|-------|
| Feature | Remove the unstable no_project scenarios from the declared end-to-end set |
| Project | — |
| Task | `20261216115814_remove-the-unstable-no-project-scenarios` |
| Plan | `20261216102138_fix-immediate-forgel-code-and-release-au` |
| Repository | `main` |
| Status | Specification |
| Version | 1.0.0 |
| Created | 2026-12-16T11:58:14+00:00 |
| Source | Plan `20261216102138_fix-immediate-forgel-code-and-release-au` |
| Author | Forgel requirements writer |

## Research

—

## Overview

In the audit of release 20261214184720470682 three no-project terminal end-to-end scenarios failed: a session stating that no project is set shows every project's own state unfiltered, a change of one project's work appears for that project and leaves the other project's state in place, and the other project's own change appears too. In recent terminal end-to-end runs those same no-project scenarios intermittently pass and fail, so the release gate depends on an unreproducible outcome. The owner cancelled the task that was to repair those scenarios and required instead that the unstable no-project scenarios be removed from the declared end-to-end set with the reason written down, while pre-existing tests of no-project behaviour stay in place.

**Outcome:** The declared end-to-end scenario set of the Forgel Code terminal gate no longer contains the intermittently passing and failing no-project scenarios, every other declared terminal scenario is unchanged, the reason for each removal is written down and reviewable, the no-project product behaviour is unchanged and still covered by the pre-existing tests of that behaviour, and the remaining declared scenarios conform to the binding rule that every tested scenario has a deterministic outcome and that state is reset completely between scenarios or related groups with a cost proportionate to the goal.

## Product Intent

Per the owner's replan instruction: the no-project terminal scenarios are not to be repaired further; instead the unstable no-project scenarios are removed from the declared end-to-end set with the justification written down, so the declared end-to-end gate covers only scenarios whose outcome is deterministic; pre-existing tests of no-project behaviour must not be removed. The owner's two binding end-to-end rules — every tested scenario has a deterministic outcome (change the criterion to a verifiable one, or remove the scenario with justification when that is impossible), and state is fully reset between scenarios or related scenario groups so execution order does not affect the outcome at a cost proportionate to the goal — apply to this task and to every remaining task of the release.

## User Experience

The owner and the release flow stop seeing the terminal end-to-end gate flip between pass and fail on the no-project scenarios: the release audit runs a declared scenario set whose every remaining scenario has a deterministic outcome and whose outcome does not depend on execution order. The owner's experience of the client's no-project mode is untouched — when the project is set neither by the folder nor by a command, the client keeps showing every daemon message unfiltered.

## Roadmap

—

## Goals

- The declared end-to-end scenario set of the Forgel Code terminal gate no longer contains the unstable no-project scenarios.
- The remaining declared terminal scenarios are unchanged and the declaration stays consistent with what the gate can execute.
- The justification for the removal is written down and reviewable.
- Pre-existing tests of no-project behaviour stay intact and passing, and the no-project product behaviour is unchanged.
- The remaining declared scenarios conform to the binding deterministic-outcome and proportionate state-reset rules.

## Non-Goals

- Repairing the no-project terminal scenarios; that work is cancelled by the owner.
- Removing or changing the no-project product behaviour: when the project is set neither by the folder nor by a command the client still shows every daemon message unfiltered.
- Removing or weakening any pre-existing test of no-project behaviour.
- Removing declared terminal scenarios that are not among the unstable no-project ones.
- Changing the two project modes, the removal of project inheritance, or any other Forgel Code behaviour.
- Changing the canonical end-to-end rules block or the instruction documents; that is a different task of this release.
- Running the full declared end-to-end set from this task; the release audit owns that run.
- Adding any automated check that reads documentation text.

## User Decisions

| ID | Decision | Source |
|----|----------|--------|
| — | D-075: the three named no-project terminal end-to-end scenarios that failed in the audit of release 20261214184720470682 must be fixed — superseded by the owner's later replan instruction below. | User decision log, D-075 (owner message 'Новые замечания в работу', item 3) |
| — | Cancel the task 'Restore the no-project real-terminal scenarios in the client': the no-project terminal scenarios are not to be repaired further; instead the unstable no_project scenarios are removed from the declared end-to-end set with the justification written down, and pre-existing tests of no-project behaviour must not be removed. This supersedes D-075. | Owner's replan message transcribed in the plan notes for release 'Fix immediate Forgel Code and release-audit defects and remove the legacy client', item 1 |
| — | Binding end-to-end rule 1: every tested end-to-end scenario must have a deterministic outcome — when the outcome cannot be verified reliably the criterion must be changed to a verifiable one, and when that is impossible the scenario must be removed with a justification. | Owner's replan message transcribed in the plan notes, item 2 (binding on every plan, specification, acceptance criterion, implementation, QA, review and release audit) |
| — | Binding end-to-end rule 2: state must be fully reset between scenarios or related groups of scenarios so that execution order does not affect the outcome, while the cost of the reset is proportionate to the goal. | Owner's replan message transcribed in the plan notes, item 2 |
| — | D-047 and D-052: exactly two project modes — an explicitly set project where only its messages show, or no project where every daemon message is shown unfiltered; project inheritance from the engine is removed. The product behaviour stays; only the unstable declared scenarios are removed. | User decision log, D-047 and D-052 |
| — | D-019, D-020 and D-071: real-terminal end-to-end verification remains mandatory, stub or simulated input is never accepted as evidence, and a skipped end-to-end check is never a pass. | User decision log, D-019, D-020, D-071 |
| — | D-023: automated checks that read documentation text are forbidden; correctness of documentation is judged by reading it. | User decision log, D-023 |

## Functional Requirements

- **FR-1**: The declared end-to-end scenario set of the Forgel Code terminal gate no longer lists the no-project scenarios whose outcome has been intermittently passing and failing in recent terminal end-to-end runs, so the release gate no longer depends on an unreproducible outcome.
- **FR-2**: Every scenario that was declared for the terminal gate before this change and is not one of the removed no-project scenarios remains declared exactly as before.
- **FR-3**: For every removed scenario the change carries a written justification that names the scenario and gives the reason, grounded in the deterministic-outcome rule: its outcome could not be verified reliably, so it was removed rather than redefined.
- **FR-4**: Pre-existing tests of no-project behaviour remain present, unweakened and passing; no test is altered or dropped to accommodate the removal.
- **FR-5**: After the removal the declared terminal scenario set names only scenarios the terminal gate can execute, and the gate is no longer asked to run a scenario that is not declared.
- **FR-6**: The remaining declared terminal scenarios are executable so that execution order does not affect the outcome: state shared between scenarios or between groups of scenarios is reset completely, and the cost of the reset is proportionate to the goal.
- **FR-7**: The change alters only which scenarios are declared: the no-project product behaviour is unchanged, the client still shows every daemon message unfiltered when no project is set by folder or by command, and that behaviour stays covered by the pre-existing tests.

## User Stories

- As the owner of the release, I want the intermittently passing and failing no-project terminal scenarios removed from the declared end-to-end set so that the release gate stops depending on an unreproducible outcome and the release audit reaches a stable verdict.
- As the owner, I want the justification for that removal written down and the pre-existing tests of no-project behaviour kept, so that the no-project product behaviour stays covered even though its unstable terminal scenarios are gone.

## Acceptance Criteria

- **AC-1**: The declared end-to-end scenario set of the Forgel Code terminal gate contains none of the unstable no-project scenarios, and the checks that validate the declared set report it as well-formed. Judged by the repository test gate and by review.
- **AC-2**: Every previously declared terminal scenario that is not one of the removed no-project scenarios is still declared unchanged. Judged by review.
- **AC-3**: The written justification for the removal names each removed scenario and states the reason grounded in the deterministic-outcome rule. Judged by review.
- **AC-4**: The pre-existing tests pass, and no pre-existing test of no-project behaviour was removed, skipped or weakened. Judged by the repository test gate and by review.
- **AC-5**: The declared terminal scenario set names only scenarios the gate can execute, and the gate is no longer asked to run a scenario that is not declared. Judged by the repository test gate and by review.
- **AC-6**: The remaining declared terminal scenarios do not rely on state established by the removed scenarios, and any shared state between scenarios or scenario groups is reset completely with a cost proportionate to the goal. Judged by review.
- **AC-7**: The no-project product behaviour is unchanged and is still covered by the pre-existing tests of that behaviour. Judged by the repository test gate and by review.

## Work Packages

### 1. The unstable no-project scenarios leave the declared end-to-end set
- The declared end-to-end scenario set of the Forgel Code terminal gate no longer lists the no-project scenarios whose outcome has been intermittently passing and failing in recent terminal end-to-end runs, so the release gate no longer depends on an unreproducible outcome.
- Every scenario that was declared for the terminal gate before this change and is not one of the removed no-project scenarios remains declared exactly as before.
- The declared end-to-end scenario set of the Forgel Code terminal gate contains none of the unstable no-project scenarios, and the checks that validate the declared set report it as well-formed. Judged by the repository test gate and by review.
- Every previously declared terminal scenario that is not one of the removed no-project scenarios is still declared unchanged. Judged by review.

### 2. The removal is justified and no-project coverage is preserved
- For every removed scenario the change carries a written justification that names the scenario and gives the reason, grounded in the deterministic-outcome rule: its outcome could not be verified reliably, so it was removed rather than redefined.
- Pre-existing tests of no-project behaviour remain present, unweakened and passing; no test is altered or dropped to accommodate the removal.
- The written justification for the removal names each removed scenario and states the reason grounded in the deterministic-outcome rule. Judged by review.
- The pre-existing tests pass, and no pre-existing test of no-project behaviour was removed, skipped or weakened. Judged by the repository test gate and by review.

### 3. The declaration stays consistent with the gate and the remaining scenarios stay order-independent
- After the removal the declared terminal scenario set names only scenarios the terminal gate can execute, and the gate is no longer asked to run a scenario that is not declared.
- The remaining declared terminal scenarios are executable so that execution order does not affect the outcome: state shared between scenarios or between groups of scenarios is reset completely, and the cost of the reset is proportionate to the goal.
- The change alters only which scenarios are declared: the no-project product behaviour is unchanged, the client still shows every daemon message unfiltered when no project is set by folder or by command, and that behaviour stays covered by the pre-existing tests.
- The declared terminal scenario set names only scenarios the gate can execute, and the gate is no longer asked to run a scenario that is not declared. Judged by the repository test gate and by review.
- The remaining declared terminal scenarios do not rely on state established by the removed scenarios, and any shared state between scenarios or scenario groups is reset completely with a cost proportionate to the goal. Judged by review.
- The no-project product behaviour is unchanged and is still covered by the pre-existing tests of that behaviour. Judged by the repository test gate and by review.

## End-to-end Scope

—

## Scope Boundaries

- Removing the intermittently passing and failing no-project scenarios from the declared end-to-end scenario set of the Forgel Code terminal gate.
- Writing the justification for the removal — which scenarios and why, grounded in the deterministic-outcome rule — so that a reviewer reads it together with the change.
- Keeping every other previously declared terminal scenario exactly as it was.
- Keeping every pre-existing test of no-project behaviour present, unweakened and passing.
- Keeping the declared terminal scenario set consistent with the scenarios the terminal gate can actually execute after the removal.
- Ensuring the remaining declared scenarios do not depend on state left by the removed scenarios and that shared state is reset completely with a proportionate cost.
- Repairing the no-project terminal scenarios; that work is cancelled by the owner.
- Removing or changing the no-project product behaviour: when the project is set neither by the folder nor by a command the client still shows every daemon message unfiltered.
- Removing or weakening any pre-existing test of no-project behaviour.
- Removing declared terminal scenarios that are not among the unstable no-project ones.
- Changing the two project modes, the removal of project inheritance, or any other Forgel Code behaviour.
- Changing the canonical end-to-end rules block or the instruction documents; that is a different task of this release.
- Running the full declared end-to-end set from this task; the release audit owns that run.
- Adding any automated check that reads documentation text.

## Risks

- An earlier recorded owner decision still asks for the three no-project terminal scenarios to be fixed, while the owner's later replan instruction cancels that repair and replaces it with the removal; the later instruction supersedes it, and if that supersession is not treated as recorded the task would contradict a recorded decision at review.
- If the declared set and the terminal gate drift — a removed scenario still referenced, or a declared scenario the gate cannot execute — the verification of the declared set fails.
- Removing the no-project terminal scenarios lowers end-to-end coverage of the no-project mode; the pre-existing tests of that behaviour are the remaining guard and must not be weakened.
- The remaining declared terminal scenarios may have other non-deterministic outcomes; this task removes only the no-project ones and leaves the rest under the release audit's full run.
- Reorganising scenario groups to satisfy the state-reset rule could make the reset cost disproportionate to the goal; the reset must stay proportionate.

## Open Questions

- None.

## Assumptions

- The declared end-to-end scenario set is part of the repository's declared end-to-end contract for the terminal gate, and the repository already has verification that the declared set is well-formed and points at scenarios that exist; that verification is the evidence that the declaration stays consistent after the removal.
- The scenarios to remove are exactly the no-project scenarios of the terminal gate that intermittently pass and fail in recent terminal end-to-end runs, including the three that failed in the audit of release 20261214184720470682; declared terminal scenarios whose outcome is not reported as intermittent stay declared.
- The removal concerns the declaration of the scenario set; the developer may adjust the terminal gate so the declaration and the executable scenarios stay consistent, without touching any test of no-project behaviour.
- The justification is written so that the reviewer reads it as part of reviewing the change.
- No external service is involved: the repository's own verification and the reviewer are the only evidence.
- Because the task removes declared scenarios rather than changing or adding scenario behaviour, it declares no end-to-end run of its own; the release audit executes the full declared set once.

## Related Documents

- AGENTS.md
- FORGEL.md

## Revision History

- 1.0.0 — initial specification for the task 'Remove the unstable no_project scenarios from the declared end-to-end set' in the engine repository, replacing the cancelled repair task and carrying the owner's two binding end-to-end rules.
- 1.1.0 — grouped requirements and acceptance criteria into three cohesive work packages of at most four acceptance criteria each, and removed implementation detail from requirements, acceptance, constraints, goals, user stories, risks, assumptions and open questions.
- 1.2.0 — gave each work package its title, and removed the remaining repository and process wording that read as an implementation step from the constraints and assumptions.


## Summary

Removed the two unstable no-project scenarios from the Forgel Code terminal end-to-end gate's declared set and from the scenarios the gate executes, keeping every other declared scenario, the no-project product behaviour and all unit tests of that behaviour untouched.

What changed:
- Declared scenario set: dropped `no_project` and `project_unfiltered` from `e2e_scenarios`; the declared set now names exactly the 42 scenarios the gate executes.
- Terminal gate runner: removed the `no_project` and `project_unfiltered` steps, the `_unfiltered_wait` and `_project_records` helpers used only by them, the now-unused `clear_session_project` import and a section comment that referred to the removed step; the runner's executable sequence now matches the declared set, and the helper judgements the unit tests of no-project behaviour exercise (`_unfiltered_block`, `_stated_state`, `_same_state` and the module-level unfiltered/no-project helpers) are kept unchanged.
- Justification (written down for review in the runner next to the sequence and in `tests/e2e/README.md`, and recorded here): `project_unfiltered` — a session with no project set showing each project's own state unfiltered as each project's work changes — failed its three checks in the audit of release 20261214184720470682 ("no project: every project's own state appears unfiltered while the session states that no project is set and names no project of its own", "no project: a change of one project's work appears for that project and leaves the other project's state in place", "no project: the other project's own change appears too, so no project's message is hidden or dropped") and passed the same checks in other recorded runs; `no_project` — a session with no project selected showing the daemon's work for every project — failed two of its three checks in a recent real-terminal run (task 20261215165428 QA) and passed them in the next run. Under the binding rule that every declared end-to-end scenario has a deterministic outcome (change the criterion to a verifiable one, or remove the scenario with justification when that is impossible), both scenarios were removed rather than redefined. `no_inheritance`, the remaining scenario that starts with no project, was not reported intermittent in the recent runs and stays declared unchanged.
- State and order: the remaining scenarios never relied on state from the removed steps (both restored work, releases and session state in their `finally` blocks); each remaining project-mode scenario parks and restores fixture work and releases and uses its own client home, so execution order is unaffected at no added reset cost.
- Added a unit test asserting the declared terminal scenario set contains neither removed scenario.

Verification: py_compile on the edited Python files; the added/scenario-declaration tests plus the pre-existing unit tests of no-project behaviour and e2e contract all pass (115 tests OK). No end-to-end run was added or executed by this task; the release audit owns the full declared set run.

## Files Changed

This task's own work only; work another task recorded is not part of it.

- `environment.yaml`
- `tests/e2e/README.md`
- `tests/e2e/run_client_terminal_e2e.py`
- `tests/test_client_terminal_verify.py`

## Commands

- `["ls", "docs/program/specs"]` → exit 0
- `["ls", "releases/0.8.0"]` → exit 0
- `["ls", "docs/program/plans"]` → exit 0
- `["ls", "docs/program"]` → exit 0
- `["ls", "docs/program/releases"]` → exit 0
- `["ls", "docs/program/releases/20261214184720470682_deliver-live-uninterrupted-visibility-of-release"]` → exit 0
- `["grep", "-n", "-E", "no_project|work_movement|other_project|no_inheritance|FAIL|fail|unknown|scenario", "docs/program/releases/20261214184720470682_deliver-live-uninterrupted-visibility-of-release/audit-e2e.txt"]` → exit 0
- `["sed", "-n", "1,120p", "tests/e2e/run_client_terminal_e2e.py"]` → exit 0
- `["grep", "-rl", "project_unfiltered", "docs/program"]` → exit 0
- `["grep", "-rn", "no project: every project's own state appears unfiltered", "docs"]` → exit 0
- `["grep", "-n", "no project:", "docs/program/releases/20261214184720470682_deliver-live-uninterrupted-visibility-of-release/audit-e2e.txt"]` → exit 0
- `["grep", "-n", "no project:", "docs/program/releases/20261213103725905113_size-a-large-product-request-by-volume-into-a-li/audit-e2e.txt"]` → exit 0
- `["grep", "-rn", "FAIL no project:", "docs/program/agent", "docs/program/releases"]` → exit 0
- `["grep", "-n", "FAIL no project\\|PASS no project", "docs/program/agent/20261215165428_restore-the-no-project-real-terminal-sce.qa.md"]` → exit 0
- `["ls", "docs/program/agent"]` → exit 0
- `["grep", "-n", "FAIL no project\\|client terminal e2e is red\\|Verdict", "docs/program/agent/20261215165428_restore-the-no-project-real-terminal-sce.transcript.jsonl"]` → exit 0
- `["grep", "-rn", "FAIL no inheritance\\|FAIL project by\\|FAIL project by command\\|FAIL project by folder", "docs/program"]` → exit 0
- `["grep", "-o", "\"step\": [0-9]*\\|Verdict: \\*\\*[A-Z]*\\*\\*\\|\"action\": \"[a-z_]*\"", "docs/program/agent/20261215165428_restore-the-no-project-real-terminal-sce.transcript.jsonl"]` → exit 0
- `["grep", "-n", "-E", "unfiltered_names_no_project|unfiltered_attribution_ok|unfiltered_mode_ok|unfiltered_block|_stated_state|_same_state|_unfiltered_wait|_project_records|_hold_live_work|_park_work|_park_releases|_restore_work|_restore_releases", "tests/e2e/run_client_terminal_e2e.py"]` → exit 0
- `["grep", "-rn", "-E", "unfiltered_names_no_project|unfiltered_attribution_ok|unfiltered_mode_ok|unfiltered_block|stated_state|same_state", "tests/test_client_terminal_behaviours.py", "tests/test_client_terminal_project_modes.py", "tests/test_client_terminal_work_state.py", "tests/test_client_terminal_identity.py", "tests/test_client_terminal_decisions.py", "tests/test_client_terminal_resume.py", "tests/test_client_terminal_verify.py"]` → exit 0
- `["grep", "-n", "-E", "def (_session|_work_session|_second_session|_client_home|_select|_still|__init__|close|_add|start|_ready|_locate_prompt|_area|_project_rows)|self\\.screen|self\\.prompt_row|self\\.repo|self\\.display|self\\.work_values|self\\.client_home|self\\._sessions", "tests/e2e/run_client_terminal_e2e.py"]` → exit 0
- `["grep", "-rn", "-E", "project_unfiltered|no_project|no_inheritance|environment\\.scenarios|\\.scenarios\\(", "tests/"]` → exit 0
- `["grep", "-rn", "-E", "project_unfiltered|no_project", "README.md", "docs/"]` → exit 0
- `["grep", "-o", "run [0-9] rc [0-9]* sec [0-9.]* fails [0-9]*\\|total fails [0-9]*\\|FAIL [^\\\\]*", "docs/program/agent/20261214190835_verify-live-progress-in-flight-indicator.transcript.jsonl"]` → exit 0
- `["sed", "-n", "250,270p", "docs/program/releases/20261214184720470682_deliver-live-uninterrupted-visibility-of-release/audit-e2e.txt"]` → exit 0
- `["grep", "-n", "# --", "tests/e2e/run_client_terminal_e2e.py"]` → exit 0
- `["grep", "-rn", "-E", "e2e_scenarios|scenarios\\(|FORGEL_E2E_SCENARIOS|ScenarioDeclaration", "tests/test_e2e.py", "tests/test_client_terminal_verify.py", "tests/test_client_terminal_decisions.py", "tests/test_e2e_policy.py"]` → exit 0
- `["grep", "-rn", "-E", "steps\\.no_project|steps\\.project_unfiltered|\\.no_project\\b|\\.project_unfiltered\\b", "tests", "src"]` → exit 0
- `["grep", "-n", "-E", "clear_session_project|set_session_project|daemon_projects_of|unfiltered_mode_ok|unfiltered_attribution_ok|unfiltered_names_no_project|project_origin\\(", "tests/e2e/run_client_terminal_e2e.py"]` → exit 0
- `["grep", "-n", "Callable", "tests/e2e/run_client_terminal_e2e.py"]` → exit 0
- `["grep", "-n", "-i", "no project\\|unfiltered\\|inherit", "tests/e2e/README.md"]` → exit 0
- `["python3", "-m", "py_compile", "tests/e2e/run_client_terminal_e2e.py", "tests/test_client_terminal_verify.py"]` → exit 0
- `["grep", "-n", "-E", "no_project|project_unfiltered|_unfiltered_wait|_project_records", "tests/e2e/run_client_terminal_e2e.py", "environment.yaml", "tests/e2e/README.md"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_client_terminal_verify", "tests.test_client_terminal_project_modes", "tests.test_client_terminal_behaviours", "tests.test_client_terminal_work_state", "tests.test_client_terminal_identity", "tests.test_client_terminal_decisions", "tests.test_client_terminal_resume", "tests.test_e2e_policy"]` → exit 0
- `["grep", "-o", "(\"[a-z_]*\", steps\\.[a-z_]*)", "tests/e2e/run_client_terminal_e2e.py"]` → exit 0
- `["grep", "-o", ":: .*\"", "environment.yaml"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_e2e.DeclaredE2ETest", "tests.test_client_terminal_verify.ScenarioDeclarationTest", "-v"]` → exit 0
- `["grep", "-n", "-A", "5", "^lint:", "Makefile"]` → exit 0
- `["grep", "-n", "-A", "20", "\"e2e\"", "docs/program/tasks/20261216115814_remove-the-unstable-no-project-scenarios.json"]` → exit 0
- `["grep", "-rn", "-i", "unfiltered\\|terminal gate\\|client terminal", "README.md", "docs/engine-behaviour.md", "docs/engine-contract.md", "CHANGELOG.md"]` → exit 2
- `["python3", "-m", "unittest", "tests.test_client_terminal_verify", "tests.test_client_terminal_project_modes", "tests.test_client_terminal_behaviours", "tests.test_client_terminal_work_state", "tests.test_client_terminal_identity", "tests.test_client_terminal_decisions", "tests.test_client_terminal_resume", "tests.test_e2e.DeclaredE2ETest", "tests.test_e2e_policy"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_client_terminal_verify", "tests.test_client_terminal_project_modes", "tests.test_client_terminal_behaviours", "tests.test_client_terminal_work_state", "tests.test_client_terminal_identity", "tests.test_client_terminal_decisions", "tests.test_client_terminal_resume", "tests.test_e2e.DeclaredE2ETest", "tests.test_e2e_policy"]` → exit 0

## Final Test Output

```
...................................................................................................................
----------------------------------------------------------------------
Ran 115 tests in 1.654s

OK

```

## Actions

- search_files: no_project @ . — find the unstable no-project terminal scenarios
- search_files: terminal.*scenario|scenario.*terminal @ . — find where terminal scenarios are declared
- read_file: environment.yaml — see the declared e2e command and scenarios
- read_file: tests/e2e/run_client_terminal_e2e.py — see the scenario registry in the terminal e2e runner
- read_file: tests/e2e/run_client_terminal_e2e.py — read the no_project step
- search_files: Restore the no-project real-terminal|20261214184720470682 @ . — find the cancelled task and audit references
- search_files: no-project|no_project @ docs/program — find spec/audit references to the unstable no-project scenarios
- search_files: def (work_state|work_movement|other_project|no_inheritance|project_command|project_unfiltered)\b @ tests/e2e/run_client_terminal_e2e.py — locate those steps
- bash: ls releases/0.8.0/ && ls docs/program/specs/ | tail -20 && ls docs/program/plans/ | tail -10 — list release artifacts and recent specs/plans
- list_files — list the 0.8.0 release artifacts including the audit
- list_files — list spec files to find the cancelled task specification
- run: ['ls', 'docs/program/specs'] — list spec files
- run: ['ls', 'releases/0.8.0'] — list 0.8.0 release artifacts
- read_file: docs/program/specs/20261215165428_restore-the-no-project-real-terminal-sce.md — read the cancelled no-project repair task spec
- run: ['ls', 'docs/program/plans'] — list plans
- search_files: work_movement|other_project|other-project|work-movement|no_inheritance @ . — find reports naming the failing scenarios and where they are declared
- search_files: run_client_terminal_e2e|e2e_scenarios @ tests — find tests validating the declared scenario set
- read_file: tests/test_client_terminal_verify.py — read the tests validating declared terminal scenarios
- read_file: tests/test_e2e.py — read e2e declaration validation tests
- read_file: tests/e2e/run_client_terminal_e2e.py — read work_state, work_movement, other_project steps
- run: ['ls', 'docs/program'] — list docs/program directories
- search_files: no project: a session|work movement: the same area|work state: a session on another project @ . — find audit reports quoting the three failing checks
- run: ['ls', 'docs/program/releases'] — list release records
- run: ["ls", "docs/program/tasks"] — list task records
- run: ['ls', 'docs/program/releases/20261214184720470682_deliver-live-uninterrupted-visibility-of-release'] — list release 0.8.0 record files including audit report
- read_file: docs/program/releases/20261214184720470682_deliver-live-uninterrupted-visibility-of-release/audit.md — read the audit report for the release whose no-project scenarios failed
- run: ['grep', '-n', '-E', 'no_project|work_movement|other_project|no_inheritance|FAIL|fail|unknown|scenario', 'docs/program/releases/20261214184720470682_deliver-live-uninterrupted-visibility-of-release/audit-e2e.txt'] — find the failing scenario names in the recorded e2e output
- read_file: docs/program/plans/20261216102138_fix-immediate-forgel-code-and-release-au.md — read the current release plan with the owner's replan instruction
- read_file: tests/e2e/README.md — read how scenario declaration and state reset are documented
- search_files: e2e_scenarios|FORGEL_E2E_SCENARIOS|def scenarios @ src — understand how declared scenarios drive the gate
- search_files: e2e_scenarios|FORGEL_E2E_SCENARIOS @ tests — see tests validating scenario declaration behaviour
- read_file: src/forgel/environment.py — read e2e_scenarios parsing contract
- read_file: src/forgel/task_qa.py — see how QA runs declared scenarios
- run: ['sed', '-n', '1,120p', 'tests/e2e/run_client_terminal_e2e.py'] — read the runner header and imports
- read_file: tests/e2e/run_client_terminal_e2e.py — read the fixture setup in main and Steps init
- read_file: tests/e2e/run_client_terminal_e2e.py — read the runner main entry
- read_file: docs/program/specs/20261216115814_verify-the-release-s-client-behaviour-in.md — see the follow-up gate task's expectations on the deterministic scenario set
- read_file: tests/e2e/run_client_terminal_e2e.py — read no_inheritance, project_command and project_unfiltered steps
- read_file: tests/e2e/run_client_terminal_e2e.py — read the rest of project_unfiltered
- run: ['grep', '-rl', 'project_unfiltered', 'docs/program'] — find program records mentioning project_unfiltered
- run: ['grep', '-rn', "no project: every project's own state appears unfiltered", 'docs'] — find recorded occurrences of the failing check name
- run: ['grep', '-n', 'no project:', 'docs/program/releases/20261214184720470682_deliver-live-uninterrupted-visibility-of-release/audit-e2e.txt'] — see every no-project check in the 0.8.0 audit run
- run: ['grep', '-n', 'no project:', 'docs/program/releases/20261213103725905113_size-a-large-product-request-by-volume-into-a-li/audit-e2e.txt'] — see every no-project check in the previous release audit run
- run: ['grep', '-rn', 'FAIL no project:', 'docs/program/agent', 'docs/program/releases'] — every recorded failure of a no-project check and its scenario
- run: ['grep', '-n', 'FAIL no project\\|PASS no project', 'docs/program/agent/20261215165428_restore-the-no-project-real-terminal-sce.qa.md'] — see which no-project checks passed and failed in the latest real-terminal run
- run: ['ls', 'docs/program/agent'] — list agent reports to find the cancelled task's QA report
- read_file: docs/program/agent/20261215165428_restore-the-no-project-real-terminal-sce.qa.md — read the cancelled task QA report header and no-project results
- run: ['grep', '-n', 'FAIL no project\\|client terminal e2e is red\\|Verdict', 'docs/program/agent/20261215165428_restore-the-no-project-real-terminal-sce.transcript.jsonl'] — check the cancelled task transcript for no_project failures across QA rounds
- run: ['grep', '-rn', 'FAIL no inheritance\\|FAIL project by\\|FAIL project by command\\|FAIL project by folder', 'docs/program'] — confirm other project-mode scenarios were never reported failing
- run: ['python3', '-c', "import json\nfor line in open('docs/program/agent/20261215165428_restore-the-no-project-real-terminal-sce.transcript.jsonl'):\n    try: d=json.loads(line)\n    except Exception: continue\n    s=d.get('step'); a=d.get('action'); t=str(d.get('target',''))[:120]\n    if s and s>=700:\n        print(s,a,t)\n"] — see the sequence of actions around the no_project failure in the cancelled task
- run: ['grep', '-o', '"step": [0-9]*\\|Verdict: \\*\\*[A-Z]*\\*\\*\\|"action": "[a-z_]*"', 'docs/program/agent/20261215165428_restore-the-no-project-real-terminal-sce.transcript.jsonl'] — scan the cancelled task transcript for its QA/review verdicts and step range
- run: ['grep', '-n', '-E', 'unfiltered_names_no_project|unfiltered_attribution_ok|unfiltered_mode_ok|unfiltered_block|_stated_state|_same_state|_unfiltered_wait|_project_records|_hold_live_work|_park_work|_park_releases|_restore_work|_restore_releases', 'tests/e2e/run_client_terminal_e2e.py'] — map helper usage across the terminal runner
- run: ['grep', '-rn', '-E', 'unfiltered_names_no_project|unfiltered_attribution_ok|unfiltered_mode_ok|unfiltered_block|stated_state|same_state', 'tests/test_client_terminal_behaviours.py', 'tests/test_client_terminal_project_modes.py', 'tests/test_client_terminal_work_state.py', 'tests/test_client_terminal_identity.py', 'tests/test_client_terminal_decisions.py', 'tests/test_client_terminal_resume.py', 'tests/test_client_terminal_verify.py'] — map helper usage in unit tests
- run: ['grep', '-n', '-E', 'def (_session|_work_session|_second_session|_client_home|_select|_still|__init__|close|_add|start|_ready|_locate_prompt|_area|_project_rows)|self\\.screen|self\\.prompt_row|self\\.repo|self\\.display|self\\.work_values|self\\.client_home|self\\._sessions', 'tests/e2e/run_client_terminal_e2e.py'] — find shared step state and session helpers to verify order independence
- read_file: tests/e2e/run_client_terminal_e2e.py — read Steps init and session helpers
- read_file: tests/e2e/run_client_terminal_e2e.py — read work session lifecycle and start step
- read_file: tests/e2e/run_client_terminal_e2e.py — read _hold_live_work to check state touched
- read_file: tests/e2e/run_client_terminal_e2e.py — read live_progress and bounded_history steps for order dependence
- read_file: tests/e2e/README.md — read the README description of the terminal gate scenarios to update it consistently
- run: ['grep', '-rn', '-E', 'project_unfiltered|no_project|no_inheritance|environment\\.scenarios|\\.scenarios\\(', 'tests/'] — find all tests referencing scenario names or declared scenarios
- run: ['grep', '-rn', '-E', 'project_unfiltered|no_project', 'README.md', 'docs/'] — find documentation mentioning the removed scenarios
- run: ['grep', '-o', 'run [0-9] rc [0-9]* sec [0-9.]* fails [0-9]*\\|total fails [0-9]*\\|FAIL [^\\\\]*', 'docs/program/agent/20261214190835_verify-live-progress-in-flight-indicator.transcript.jsonl'] — see which no-project scenarios were found intermittently failing in the previous gate task
- run: ['sed', '-n', '250,270p', 'docs/program/releases/20261214184720470682_deliver-live-uninterrupted-visibility-of-release/audit-e2e.txt'] — read the 0.8.0 audit e2e output around the no-project failures
- run: ['grep', '-n', '# --', 'tests/e2e/run_client_terminal_e2e.py'] — list section headers in the runner to update the removed ones cleanly
- read_file: tests/e2e/run_client_terminal_e2e.py — read exact text around the no_project step for deletion
- read_file: tests/test_e2e_policy.py — read how e2e_scenarios and policy are tested
- run: ['grep', '-rn', '-E', 'e2e_scenarios|scenarios\\(|FORGEL_E2E_SCENARIOS|ScenarioDeclaration', 'tests/test_e2e.py', 'tests/test_client_terminal_verify.py', 'tests/test_client_terminal_decisions.py', 'tests/test_e2e_policy.py'] — find existing declared-scenario verification tests to extend
- run: ['grep', '-rn', '-E', 'steps\\.no_project|steps\\.project_unfiltered|\\.no_project\\b|\\.project_unfiltered\\b', 'tests', 'src'] — confirm no other code references the removed steps
- edit_file: environment.yaml — Remove the unstable no-project scenarios from the declared terminal scenario set
- edit_file: tests/e2e/run_client_terminal_e2e.py — Drop the removed no-project scenario from the runner docstring
- edit_file: tests/e2e/run_client_terminal_e2e.py — Rename the section header that referred to the removed no-project scenario
- read_file: tests/e2e/run_client_terminal_e2e.py — read the end of the no_project step before deleting it
- read_file: tests/e2e/run_client_terminal_e2e.py — read the full no_project method text to remove it
- run: ['grep', '-n', '-E', 'clear_session_project|set_session_project|daemon_projects_of|unfiltered_mode_ok|unfiltered_attribution_ok|unfiltered_names_no_project|project_origin\\(', 'tests/e2e/run_client_terminal_e2e.py'] — find which imports and helpers lose their last use when the two scenarios go
- read_file: tests/test_client_terminal_project_modes.py — see which runner helpers the unit tests import
- edit_file: tests/e2e/run_client_terminal_e2e.py — Remove the unstable no_project scenario step from the terminal gate
- read_file: tests/e2e/run_client_terminal_e2e.py — read the project_unfiltered step text before removing it
- edit_file: tests/e2e/run_client_terminal_e2e.py — Remove the unstable project_unfiltered scenario step from the terminal gate
- read_file: tests/e2e/run_client_terminal_e2e.py — read the _unfiltered_wait helper before deleting it
- read_file: tests/e2e/run_client_terminal_e2e.py — read the _project_records helper before deleting it
- read_file: tests/e2e/run_client_terminal_e2e.py — read _unfiltered_wait and nearby helpers before deleting the unused one
- edit_file: tests/e2e/run_client_terminal_e2e.py — Delete the session wait helper that only the removed no-project scenarios used
- edit_file: tests/e2e/run_client_terminal_e2e.py — Delete the project-record helper that only the removed no-project scenarios used
- edit_file: tests/e2e/run_client_terminal_e2e.py — Drop the import whose only use was the removed no_project scenario
- run: ['grep', '-n', 'Callable', 'tests/e2e/run_client_terminal_e2e.py'] — check whether Callable is still used after removing the helper
- read_file: tests/e2e/run_client_terminal_e2e.py — read the scenario sequence to update it
- read_file: tests/e2e/run_client_terminal_e2e.py — read the sequence block location
- edit_file: tests/e2e/run_client_terminal_e2e.py — Remove the removed scenarios from the executable sequence and record the justification
- edit_file: tests/e2e/run_client_terminal_e2e.py — Drop the typing import no longer used after the helper removal
- run: ['grep', '-n', '-i', 'no project\\|unfiltered\\|inherit', 'tests/e2e/README.md'] — find every README passage describing the removed no-project scenarios
- edit_file: tests/e2e/README.md — Drop the removed no-project scenario from the README's step list
- edit_file: tests/e2e/README.md — Update the README project-mode paragraph to the remaining declared scenarios
- edit_file: tests/e2e/README.md — Drop the session of the removed no-project scenario from the README
- read_file: tests/e2e/README.md — read the README passage where the removal justification belongs
- edit_file: tests/e2e/README.md — Record the written justification for removing the two no-project scenarios
- edit_file: tests/test_client_terminal_verify.py — Add a unit test that the declared terminal scenario set excludes the removed no-project scenarios
- run: ['python3', '-m', 'py_compile', 'tests/e2e/run_client_terminal_e2e.py', 'tests/test_client_terminal_verify.py'] — compile the edited files to catch syntax errors
- run: ['grep', '-n', '-E', 'no_project|project_unfiltered|_unfiltered_wait|_project_records', 'tests/e2e/run_client_terminal_e2e.py', 'environment.yaml', 'tests/e2e/README.md'] — check the remaining mentions in the edited files
- run: ['python3', '-m', 'unittest', 'tests.test_client_terminal_verify', 'tests.test_client_terminal_project_modes', 'tests.test_client_terminal_behaviours', 'tests.test_client_terminal_work_state', 'tests.test_client_terminal_identity', 'tests.test_client_terminal_decisions', 'tests.test_client_terminal_resume', 'tests.test_e2e_policy'] — run the unit tests covering the changed declaration and runner helpers
- run: ['grep', '-o', '("[a-z_]*", steps\\.[a-z_]*)', 'tests/e2e/run_client_terminal_e2e.py'] — list the runner's executable scenarios to compare with the declaration
- run: ['grep', '-o', ':: .*"', 'environment.yaml'] — list the declared scenario names
- run: ['python3', '-m', 'unittest', 'tests.test_e2e.DeclaredE2ETest', 'tests.test_client_terminal_verify.ScenarioDeclarationTest', '-v'] — verify the declared e2e contract and scenario declaration checks
- run: ['grep', '-n', '-A', '5', '^lint:', 'Makefile'] — see what the lint target runs before optionally running it on the changed files
- read_file: docs/program/tasks/20261216115814_verify-the-release-s-client-behaviour-in.json — see which scenario names the gate task's record references
- run: ['grep', '-n', '-A', '20', '"e2e"', 'docs/program/tasks/20261216115814_remove-the-unstable-no-project-scenarios.json'] — check the task's declared e2e scope
- run: ['grep', '-rn', '-i', 'unfiltered\\|terminal gate\\|client terminal', 'README.md', 'docs/engine-behaviour.md', 'docs/engine-contract.md', 'CHANGELOG.md'] — check other documentation mentioning the removed no-project scenarios
- run: ['python3', '-m', 'unittest', 'tests.test_client_terminal_verify', 'tests.test_client_terminal_project_modes', 'tests.test_client_terminal_behaviours', 'tests.test_client_terminal_work_state', 'tests.test_client_terminal_identity', 'tests.test_client_terminal_decisions', 'tests.test_client_terminal_resume', 'tests.test_e2e.DeclaredE2ETest', 'tests.test_e2e_policy'] — run the exact test command reported at completion
- read_file: tests/e2e/run_client_terminal_e2e.py — review the edited sequence block
- read_file: tests/e2e/README.md — review the edited README passages
