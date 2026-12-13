# Agent Run: Restore the green self-hosting and control end-to-end runs

- Task: `20261212203809_restore-the-green-self-hosting-and-contr`
- Status: `done`
- Repository: `main`
- Steps: 97
- Finished: 2026-12-13T00:09:03+00:00

## Requirements

- see the task specification below

## Acceptance Criteria

- see the task specification below

## Constraints

- see the task specification below

## Assumptions

- The accepted environment contract is already the one the product enforces (build/image, setup, e2e), so the fix brings the two proof-run fixtures to that form instead of widening the contract.
- The control run now reports failure when it judged no step, matching the self-hosting run: an empty step list is not success.
- The per-run report() function is a reporting seam only; the judged steps themselves are unchanged.

## Test Removals

- none

## Context

- Window limit: 1000000 tokens (usable 800000)
- Sessions: 1
- Handoffs: 0
- Model calls: 97
- Estimated input tokens (all calls): 8737955
- Provider input/output tokens: 10493446 / 36741
- Provider cache hit/miss tokens: 10310528 / 182918
- Estimated prompt at the end: 186738 tokens
- State: not needed

## Specification (`docs/program/specs/20261212203809_restore-the-green-self-hosting-and-contr.md`)

# Task Spec: Restore the green self-hosting and control end-to-end runs

## Document Information

| Field | Value |
|-------|-------|
| Feature | Restore the green self-hosting and control end-to-end runs |
| Project | — |
| Task | `20261212203809_restore-the-green-self-hosting-and-contr` |
| Plan | `` |
| Repository | `main` |
| Status | Specification |
| Version | 1.0.0 |
| Created | 2026-12-13T00:02:59+00:00 |
| Source | Plan `` |
| Author | Forgel requirements writer |

## Research

—

## Overview

Taking in a project and planning its first change, and the product's own proof runs that exercise the whole pipeline, cannot succeed: a project whose environment description declares only how it is built, how it is prepared and how it is exercised end to end is not accepted, so the proof runs stop on a project's own description instead of proving the pipeline. The release that depends on them stays red and nothing downstream can be shown to work.

**Outcome:** A project described only by how it is built, prepared and exercised end to end is taken in and its first change is planned into a recorded task, while a declared step that genuinely fails is still reported as a failure. With that, the proof run of the product on itself drives one release through every stage of its cycle once and in order, waits at the human approval point until a decision is recorded, finishes the remaining stages and ends in success, and the proof run of a project with its own control drives from taking in the project through planning to a recorded task and completes every step. Both runs report success only when every step succeeded, so a regression turns them red again.

## Product Intent

Forgel is an autonomous software studio whose daemon turns the owner's product requests into reviewed, audited and published releases; the product's own proof runs are the standing evidence that this pipeline works, so they must be green against the project environments the product actually accepts.

## User Experience

The owner asks for a project to be taken in and for a first change to be planned, and it is planned into a recorded task instead of failing on the project's own environment description. The evidence that the pipeline works completes every step and stops only where the owner's approval is required.

## Roadmap

—

## Goals

- A project described only by how it is built, prepared and exercised end to end is taken in and its first change planned into a recorded task.
- The proof run of the product on itself completes every stage of its cycle and ends in success.
- The proof run of a project with its own control plans the project through to a recorded task and completes successfully.
- Both proof runs turn red again when any of their steps regresses.

## Non-Goals

- Redesigning the environment contract or accepting step kinds beyond the ones the product already accepts.
- Changing the release audit or publication policy.
- Changing the interactive client or its own verification.
- Weakening, skipping or deleting an existing test to obtain a green result.
- Making a failing step look acceptable in order to obtain a green run.

## User Decisions

| ID | Decision | Source |
|----|----------|--------|
| — | The accepted environment contract declares building, preparing and end-to-end exercises only; unit tests belong to each repository's own verification and the release audit runs each repository's suite once. | FORGEL.md, AGENTS.md and the project decision list: D-125 |
| — | End-to-end verification is the real user experience on the full product stack; user behaviour is never replaced by a stub, fake screen, recorded transcript, simulated input or any bypass of the product's own interface, and a skipped end-to-end check is never a pass. | FORGEL.md and AGENTS.md end-to-end verification rules: D-112 |
| — | Review is the last stage: a task whose independent review passes is done, with no separate acceptance state or owner sign-off. | FORGEL.md and AGENTS.md: D-120 |
| — | Tests that read documentation text are forbidden; correctness of documentation is judged by reading it. | FORGEL.md documentation rules and the project decision list: D-023 |

## Functional Requirements

- **FR-1**: A project whose environment description declares only how it is built, how it is prepared and how it is exercised end to end is accepted both when the project is taken in and when its first change is planned, and is never reported as incomplete or invalid for lacking a unit-test step.
- **FR-2**: Planning the first change of such a project reaches a recorded task with no failure attributed to the project's environment description.
- **FR-3**: A declared step that genuinely fails is still reported as a failure in that project's results; accepting the description never suppresses, downgrades or hides a step result.
- **FR-4**: The proof run of the product on itself drives every stage of one release cycle once and in order, waits at the human approval point while no decision is recorded, completes the remaining stages once a decision is recorded, and ends in success.
- **FR-5**: The proof run of a project with its own control takes in the project, plans its first change into a recorded task, and completes every step it drives successfully through to the end of the run.
- **FR-6**: Each of the two proof runs reports success only when every step of that run succeeded, and reports failure when any step fails.

## User Stories

- As the owner, I want a project described only by how it is built, prepared and exercised end to end to be accepted, so that taking in a project and planning its first change do not fail on its own description.
- As the owner, I want the product's own proof to complete every stage and stop only where my approval is required, so that I can trust the pipeline.
- As the owner, I want a project with its own control planned through to a recorded task, so that this arrangement is shown to work.
- As the owner, I want a genuinely failing step to stay a failure, so that a green result means the product works rather than that validation was relaxed.

## Acceptance Criteria

- **AC-1**: A project whose environment description declares only how it is built, prepared and exercised end to end is taken in and planned without error, and its plan records at least one task.
- **AC-2**: The first change of a project that declares no unit-test step is planned through to a recorded task with no failure attributed to its environment description.
- **AC-3**: A declared build, preparation or end-to-end step that actually fails is still shown as a failure in that project's results.
- **AC-4**: The proof run of the product on itself reports that every stage of its cycle ran once and in order, that it waited at the human approval point while no decision was recorded, that it completed after the recorded decision, and that it ended in success.
- **AC-5**: The proof run of a project with its own control reports the planned first change as a recorded task and reports every step it drove as completed successfully.
- **AC-6**: Each of the two proof runs reports failure when one of its steps fails, so a re-introduced regression turns that run red again.

## Work Packages

### 1. Accepting a project environment description without a unit-test step
- A project whose environment description declares only how it is built, how it is prepared and how it is exercised end to end is accepted both when the project is taken in and when its first change is planned, and is never reported as incomplete or invalid for lacking a unit-test step.
- Planning the first change of such a project reaches a recorded task with no failure attributed to the project's environment description.
- A declared step that genuinely fails is still reported as a failure in that project's results; accepting the description never suppresses, downgrades or hides a step result.
- A project whose environment description declares only how it is built, prepared and exercised end to end is taken in and planned without error, and its plan records at least one task.
- The first change of a project that declares no unit-test step is planned through to a recorded task with no failure attributed to its environment description.
- A declared build, preparation or end-to-end step that actually fails is still shown as a failure in that project's results.

### 2. The self-hosting cycle completes through its stages and the human approval point
- The proof run of the product on itself drives every stage of one release cycle once and in order, waits at the human approval point while no decision is recorded, completes the remaining stages once a decision is recorded, and ends in success.
- The proof run of the product on itself reports that every stage of its cycle ran once and in order, that it waited at the human approval point while no decision was recorded, that it completed after the recorded decision, and that it ended in success.

### 3. The control run reaches a recorded task and completes every step
- The proof run of a project with its own control takes in the project, plans its first change into a recorded task, and completes every step it drives successfully through to the end of the run.
- The proof run of a project with its own control reports the planned first change as a recorded task and reports every step it drove as completed successfully.

### 4. Both proof runs report failure when a step fails
- Each of the two proof runs reports success only when every step of that run succeeded, and reports failure when any step fails.
- Each of the two proof runs reports failure when one of its steps fails, so a re-introduced regression turns that run red again.

## End-to-end Scope

—

## Scope Boundaries

- Accepting a project environment description that declares only how the project is built, prepared and exercised end to end, and never reporting it as incomplete for lacking a unit-test step.
- Planning the first change of such a project into a recorded task.
- Continuing to report a declared step that genuinely fails as a failure.
- Completing the proof run of the product on itself: every stage of one release cycle once and in order, waiting at the human approval point and finishing after the decision.
- Completing the proof run of a project whose control lives in its own repository, from taking the project in through planning to a recorded task and every further step it drives.
- Making both proof runs report success only when every step succeeded.
- Redesigning the environment contract or accepting step kinds beyond the ones the product already accepts.
- Changing the release audit or publication policy.
- Changing the interactive client or its own verification.
- Weakening, skipping or deleting an existing test to obtain a green result.
- Making a failing step look acceptable in order to obtain a green run.

## Risks

- Accepting the description could be achieved by loosening validation in general, which would let genuinely incomplete environments through; the requirement that a failing step stays a failure guards this only if it is honoured.
- A proof run may still fail for an unrelated reason after its description is accepted, leaving the release red on a different cause.
- Long proof runs may be slow or flaky, and flakiness could be mistaken for a passing fix.
- Other end-to-end verification may use the same kind of project description and could regress if the accepted form changes without covering it.
- If the behaviour is demonstrated only for manufactured example projects and not for a real project description, it can look fixed while remaining wrong in use.

## Open Questions

- None.

## Assumptions

- The accepted contract is already fixed by decision D-125, so what must change is how a project's own environment description is accepted, not the contract itself.
- The stage order of the proof run of the product on itself and its pause at the human approval point are designed behaviour that stays as it is.
- The later steps the proof run of a project with its own control drives, including version assignment, audit, finalization and publication records, are specified elsewhere and must keep succeeding; this task only requires the run to reach and complete them.
- Where a project's own environment description declares a step kind outside the accepted contract, the description is brought to the accepted form rather than the contract being widened.
- Both proof runs stay self-contained and need no external service to exercise the behaviour under test.

## Related Documents

- FORGEL.md
- AGENTS.md
- environment.yaml
- tests/e2e/README.md

## Revision History

- 1.0.0 — initial specification.
- 1.1.0 — grouped requirements and acceptance into four cohesive work packages and removed implementation detail from requirements, acceptance, constraints, goals, user stories, risks and assumptions.
- 1.2.0 — gave every work package a title and restated the proof runs as observable behaviour instead of named artifacts.


## Summary

Restored the two red proof runs by bringing their fixtures to the environment contract the product actually accepts, and locked the behaviour with unit tests.

Root cause: both proof runs built a fixture whose environment description still declared a unit-test step, a step kind the accepted contract no longer has (D-125). The loader rejected the description, planning failed with "unknown field(s): test", and both runs went red on the project's own description instead of proving the pipeline.

What changed:
- tests/e2e/run_self_hosting_e2e.py and tests/e2e/run_control_e2e.py: the fixtures now declare how the project is built (image), prepared (setup) and exercised end to end (e2e), and no unit-test step. Both runs report green again: the self-hosting run drives every stage of its cycle once in order, parks at the human approval point, runs the remaining stages after the recorded decision and ends green; the control run takes the project in, plans its first change into a recorded task and completes every step through publication.
- Each driver's step reporting was extracted into a `report()` function that main() uses, so the "green only when every judged step passed" rule is real production code with a real failure path: a failed step, a crash, or a run that judged no step makes the run red and names it.
- tests/e2e/README.md: removed the stale statement that the gate contract declares a unit-test step.
- Unit tests added (repo gate, no e2e run added to the test command):
  - tests/test_e2e.py: ProofRunContractTest loads each proof run's own fixture through the real loader and asserts it declares the accepted setup/e2e steps; ProofRunReportTest asserts each run reports success only when every step passed and reports failure for a failed step, a crash, and a run with no judged step.
  - tests/test_adopt.py: a project describing only how it is built, prepared and exercised end to end is taken in, its contract loads, and the description is carried into the project instructions with no "invalid environment" report.
  - tests/test_planner.py: the first change of such a project is planned into recorded tasks, with no failure and no "invalid environment" attributed to the description.
  - tests/test_task_qa.py: a declared end-to-end step that actually fails is still a failure with its own exit code — never skipped or passed for lack of a unit-test step.

Verification: both proof runs were executed and reported green in this session; the four touched unit-test modules (85 tests) pass.

## Files Changed

- `tests/e2e/README.md`
- `tests/e2e/run_control_e2e.py`
- `tests/e2e/run_self_hosting_e2e.py`
- `tests/test_adopt.py`
- `tests/test_e2e.py`
- `tests/test_planner.py`
- `tests/test_task_qa.py`

## Commands

- `["ls", "src/forgel"]` → exit 0
- `["ls", "tests"]` → exit 0
- `["grep", "-rn", "tests", "src/forgel/environment.py"]` → exit 1
- `["ls", "tests/e2e"]` → exit 0
- `["grep", "-rn", "unit test\\|unit-test\\|unittest\\|tests\\b", "src/forgel/adopt.py"]` → exit 0
- `["grep", "-rln", "COMMAND_FIELDS", "src", "tests"]` → exit 0
- `["grep", "-rn", "incomplete", "src/forgel"]` → exit 0
- `["grep", "-rn", "environment", "src/forgel/contract.py"]` → exit 0
- `["wc", "-l", "tests/e2e/run_self_hosting_e2e.py", "tests/e2e/run_control_e2e.py", "tests/e2e/gate_report.py", "tests/e2e/scripted_responder.py"]` → exit 0
- `["env", "FORGEL_MODEL_MODE=script", "PYTHONPATH=src", "python", "tests/e2e/run_self_hosting_e2e.py"]` → exit 127
- `["python3", "-V"]` → exit 0
- `["python3", "tests/e2e/run_self_hosting_e2e.py"]` → exit 1
- `["python3", "tests/e2e/run_control_e2e.py"]` → exit 1
- `["grep", "-rn", "e2e\\|environment", "src/forgel/planner.py"]` → exit 0
- `["grep", "-rn", "environment\\|load_environment", "src/forgel/adopt.py"]` → exit 0
- `["grep", "-rn", "gate_report", "tests", "src"]` → exit 0
- `["grep", "-rn", "environment.e2e\\|\\.commands(\\|env_steps\\|e2e_result", "src/forgel"]` → exit 0
- `["grep", "-rn", "unknown field", "tests"]` → exit 0
- `["grep", "-rn", "^        \"test:\\\\|\\\\ntest:\\\\|test:\\n", "tests"]` → exit 1
- `["grep", "-rn", "test:", "tests", "--include=*.py"]` → exit 0
- `["grep", "-rn", "run_self_hosting\\|run_control_e2e\\|selfhost\\|control repository", "tests", "--include=*.py"]` → exit 0
- `["grep", "-rn", "environment.yaml", "tests", "--include=*.py"]` → exit 0
- `["python3", "tests/e2e/run_self_hosting_e2e.py"]` → exit 1
- `["python3", "tests/e2e/run_self_hosting_e2e.py"]` → exit 1
- `["env", "FORGEL_MODEL_MODE=script", "PYTHONPATH=src", "python3", "tests/e2e/run_self_hosting_e2e.py"]` → exit 0
- `["env", "PYTHONPATH=src", "python3", "tests/e2e/run_control_e2e.py"]` → exit 0
- `["grep", "-n", "class AdoptResult\\|^@dataclass", "src/forgel/adopt.py"]` → exit 0
- `["grep", "-n", "e2e", "tests/test_task_qa.py"]` → exit 0
- `["grep", "-rn", "\\.setup\\|commands(\\\"setup\\\")", "src/forgel"]` → exit 0
- `["env", "PYTHONPATH=src", "python3", "tests/e2e/run_control_e2e.py"]` → exit 0
- `["grep", "-n", "def detect\\|def control\\|def is_linked", "src/forgel/layout.py"]` → exit 0
- `["grep", "-n", "def write_program", "-A", "25", "src/forgel/program_manifest.py"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_e2e.ProofRunContractTest", "tests.test_e2e.ProofRunReportTest", "-v"]` → exit 0
- `["grep", "-n", "^class \\|def test_a_contract", "tests/test_adopt.py"]` → exit 0
- `["grep", "-n", "def test_", "tests/test_adopt.py"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_adopt.AdoptTest.test_a_contract_without_a_unit_test_step_is_accepted", "-v"]` → exit 1
- `["python3", "-m", "unittest", "tests.test_adopt.AdoptTest.test_a_contract_without_a_unit_test_step_is_accepted", "-v"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_planner.PlannerTest.test_the_first_change_is_planned_without_a_unit_test_step", "-v"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_task_qa.TaskQATest.test_a_failing_declared_step_is_still_a_failure", "-v"]` → exit 0
- `["env", "FORGEL_MODEL_MODE=script", "PYTHONPATH=src", "python3", "tests/e2e/run_self_hosting_e2e.py"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_e2e", "tests.test_adopt", "tests.test_planner", "tests.test_task_qa", "tests.test_environment"]` → exit 0
- `["grep", "-rn", "declares `test`", "docs", "tests", "README.md", "CONTRIBUTING.md", "PLAN.md"]` → exit 0
- `["python3", "-m", "compileall", "-q", "tests/e2e", "tests/test_e2e.py", "tests/test_adopt.py", "tests/test_planner.py", "tests/test_task_qa.py"]` → exit 0
- `["env", "PYTHONPATH=src", "python3", "tests/e2e/run_control_e2e.py"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_e2e", "tests.test_adopt", "tests.test_planner", "tests.test_task_qa"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_e2e", "tests.test_adopt", "tests.test_planner", "tests.test_task_qa"]` → exit 0

## Final Test Output

```
.....................................................................................
----------------------------------------------------------------------
Ran 85 tests in 21.142s

OK
[intake] running
[intake] completed
[jurisdiction] running
[jurisdiction] completed
[recipe] running
[recipe] completed
[architecture] running
[architecture] completed
[repo_plan] running
[repo_plan] completed
[feature_plan] running
[feature_plan] completed
[spec] running
[spec] completed
[spec_review] running
[spec_review] completed
[dev] running
[dev] completed
[review] running
[review] completed
[qa] running
[qa] completed
[acceptance] running
[acceptance] completed
[audit] running
[audit] completed
[approval] running
[approval] awaiting staging approval (pending)
[approval] running
[approval] completed
[done] running
[done] completed
[intake] running
[intake] completed
[jurisdiction] running
[jurisdiction] completed
[recipe] running
[recipe] completed
[architecture] running
[architecture] completed
[repo_plan] running
[repo_plan] completed
[feature_plan] running
[feature_plan] completed
[spec] running
[spec] completed
[spec_review] running
[spec_review] completed
[dev] running
[dev] completed
[review] running
[review] completed
[qa] running
[qa] completed
[acceptance] running
[acceptance] completed
[audit] running
[audit] completed
[approval] running
[approval] awaiting staging approval (pending)
[approval] running
[approval] completed
[done] running
[done] completed
[intake] running
[intake] completed
[jurisdiction] running
[jurisdiction] completed
[recipe] running
[recipe] completed
[architecture] running
[architecture] completed
[repo_plan] running
[repo_plan] completed
[feature_plan] running
[feature_plan] completed
[spec] running
[spec] completed
[spec_review] running
[spec_review] completed
[dev] running
[dev] completed
[review] running
[review] completed
[qa] running
[qa] completed
[acceptance] running
[acceptance] completed
[audit] running
[audit] completed
[approval] running
[approval] awaiting staging approval (pending)
[approval] running
[approval] completed
[done] running
[done] completed
[review] running
[review] completed
[qa] running
[qa] completed
[acceptance] running
[acceptance] completed
[audit] running
[audit] completed
[approval] running
[approval] awaiting staging approval (pending)
[approval] running
[approval] completed
[done] running
[done] completed
[intake] running
[intake] completed
[jurisdiction] running
[jurisdiction] completed
[recipe] running
[recipe] completed
[architecture] running
[architecture] completed
[repo_plan] running
[repo_plan] completed
[feature_plan] running
[feature_plan] completed
[spec] running
[spec] completed
[spec_review] running
[spec_review] completed
[dev] running
[dev] completed
[review] running
[review] completed
[qa] running
[qa] completed
[acceptance] running
[acceptance] completed
[audit] running
[audit] completed
[approval] running
[approval] awaiting staging approval (pending)
[approval] running
[approval] completed
[done] running
[done] completed
[review] running
[review] completed
[qa] running
[qa] completed
[acceptance] running
[acceptance] completed
[audit] running
[audit] completed
[approval] running
[approval] awaiting staging approval (pending)
[approval] running
[approval] completed
[done] running
[done] completed

```

## Actions

- bash: ls -la && echo "---" && ls tests/ && echo "---" && ls tests/e2e 2>/dev/null | head -50 — Survey repository layout and test folders
- bash: cat environment.yaml 2>/dev/null; echo "---"; cat .forgelpaths 2>/dev/null — Read the environment contract the requirements refer to
- list_files — See repository root layout
- read_file: environment.yaml — Read the environment contract
- list_files — Inspect core modules
- list_files — Inspect test layout
- run: ['ls', 'src/forgel'] — List core modules
- run: ['ls', 'tests'] — List tests
- run: ['grep', '-rn', 'tests', 'src/forgel/environment.py'] — Find test-step handling in environment module
- run: ['ls', 'tests/e2e'] — List e2e scripts
- read_file: src/forgel/environment.py — Read environment contract handling
- run: ['grep', '-rn', 'unit test\\|unit-test\\|unittest\\|tests\\b', 'src/forgel/adopt.py'] — Look for test-step expectations in adoption
- run: ['grep', '-rln', 'COMMAND_FIELDS', 'src', 'tests'] — Find users of command fields
- run: ['grep', '-rn', 'incomplete', 'src/forgel'] — Find incomplete-environment reporting
- run: ['grep', '-rn', 'environment', 'src/forgel/contract.py'] — Check contract module references to environment
- read_file: tests/e2e/README.md — Understand e2e harness conventions
- run: ['wc', '-l', 'tests/e2e/run_self_hosting_e2e.py', 'tests/e2e/run_control_e2e.py', 'tests/e2e/gate_report.py', 'tests/e2e/scripted_responder.py'] — Size of e2e scripts
- run: ['env', 'FORGEL_MODEL_MODE=script', 'PYTHONPATH=src', 'python', 'tests/e2e/run_self_hosting_e2e.py'] — Observe the self-hosting e2e failure
- run: ['python3', '-V'] — Check python availability
- run: ['python3', 'tests/e2e/run_self_hosting_e2e.py'] — Run self-hosting e2e to observe failure
- read_file: tests/e2e/run_self_hosting_e2e.py — Read self-hosting e2e driver
- read_file: tests/e2e/run_control_e2e.py — Read control e2e driver
- run: ['python3', 'tests/e2e/run_control_e2e.py'] — Observe control e2e failure
- run: ['grep', '-rn', 'e2e\\|environment', 'src/forgel/planner.py'] — Find planner environment validation
- run: ['grep', '-rn', 'environment\\|load_environment', 'src/forgel/adopt.py'] — Find adoption environment checks
- read_file: src/forgel/adopt.py — Understand adoption environment reporting
- read_file: src/forgel/planner.py — Read integration_problem e2e requirement logic
- read_file: tests/test_e2e.py — See how the suite covers the declared e2e gates
- read_file: tests/e2e/gate_report.py — Read the shared gate reporting helper
- run: ['grep', '-rn', 'gate_report', 'tests', 'src'] — Find users of gate_report
- run: ['grep', '-rn', 'environment.e2e\\|\\.commands(\\|env_steps\\|e2e_result', 'src/forgel'] — Find where declared environment steps are executed
- read_file: src/forgel/task_qa.py — Understand which environment steps QA executes
- run: ['grep', '-rn', 'unknown field', 'tests'] — Check existing tests for unknown environment fields
- run: ['grep', '-rn', '^        "test:\\\\|\\\\ntest:\\\\|test:\\n', 'tests'] — Find test fixtures declaring the removed test field
- run: ['grep', '-rn', 'test:', 'tests', '--include=*.py'] — Find fixtures still declaring a test step
- run: ['grep', '-rn', 'run_self_hosting\\|run_control_e2e\\|selfhost\\|control repository', 'tests', '--include=*.py'] — Find existing unit coverage of the two drivers
- read_file: tests/test_environment.py — Read environment test referencing self-hosting script
- read_file: tests/test_environment.py — Read the plain-contract tests
- edit_file: tests/e2e/run_self_hosting_e2e.py — Bring the self-hosting fixture to the accepted contract
- run: ['grep', '-rn', 'environment.yaml', 'tests', '--include=*.py'] — Find tests writing environment contracts
- read_file: tests/test_task_qa.py — See QA test setup and e2e check assertions
- read_file: tests/test_planner.py — See planner test with an environment contract
- read_file: tests/test_planner.py — Read planner test harness setup
- read_file: tests/test_adopt.py — Read adoption test helpers
- edit_file: tests/e2e/run_control_e2e.py — Bring the control fixture to the accepted contract
- read_file: tests/e2e/run_self_hosting_e2e.py — Locate constants block to add the fixture steps
- edit_file: tests/e2e/run_self_hosting_e2e.py — Name the fixture's declared steps
- run: ['python3', 'tests/e2e/run_self_hosting_e2e.py'] — Rerun self-hosting e2e after fixture fix
- edit_file: tests/e2e/run_self_hosting_e2e.py — Fix quoting of the declared steps
- read_file: tests/e2e/run_self_hosting_e2e.py — Review the fixture writer
- edit_file: tests/e2e/run_self_hosting_e2e.py — Quote the steps as YAML single-quoted scalars
- read_file: tests/e2e/run_self_hosting_e2e.py — Verify the fixture writer
- run: ['python3', 'tests/e2e/run_self_hosting_e2e.py'] — Rerun self-hosting e2e
- run: ['env', 'FORGEL_MODEL_MODE=script', 'PYTHONPATH=src', 'python3', 'tests/e2e/run_self_hosting_e2e.py'] — Run self-hosting e2e with the declared model mode
- run: ['env', 'PYTHONPATH=src', 'python3', 'tests/e2e/run_control_e2e.py'] — Run control e2e after fixture fix
- read_file: Makefile — See how the suite and e2e are invoked
- run: ['grep', '-n', 'class AdoptResult\\|^@dataclass', 'src/forgel/adopt.py'] — Find the adoption result type
- read_file: tests/test_task_qa.py — Read an existing QA e2e test
- run: ['grep', '-n', 'e2e', 'tests/test_task_qa.py'] — Find existing e2e QA tests
- read_file: tests/test_task_qa.py — Confirm the failing e2e step test
- run: ['grep', '-rn', '\\.setup\\|commands(\\"setup\\")', 'src/forgel'] — Find where declared setup steps run
- read_file: src/forgel/orchestrator.py — Read how declared setup/e2e steps are exercised and reported
- read_file: tests/e2e/run_self_hosting_e2e.py — Read main to extract the reporting seam
- edit_file: tests/e2e/run_self_hosting_e2e.py — Extract the self-hosting report so its failure path is real, testable code
- edit_file: tests/e2e/run_control_e2e.py — Extract the control report so its failure path is real, testable code
- read_file: tests/e2e/run_control_e2e.py — Read end of control main to replace the inline report
- edit_file: tests/e2e/run_control_e2e.py — Route the control run through its report
- run: ['env', 'PYTHONPATH=src', 'python3', 'tests/e2e/run_control_e2e.py'] — Verify the control run still reports green
- run: ['grep', '-n', 'def detect\\|def control\\|def is_linked', 'src/forgel/layout.py'] — Understand layout detection for a plain repo
- read_file: src/forgel/layout.py — Read layout detection
- read_file: src/forgel/layout.py — Read control path resolution
- read_file: tests/test_environment.py — Read environment loading tests
- read_file: tests/test_planner.py — Read planner test client helper and a basic plan test
- run: ['grep', '-n', 'def write_program', '-A', '25', 'src/forgel/program_manifest.py'] — See how the adoption summary is recorded
- read_file: src/forgel/adopt.py — See where the repository summary is written
- read_file: tests/test_task_qa.py — Read QA test helpers and setup
- read_file: tests/test_task_qa.py — Read the task helper
- read_file: tests/e2e/run_control_e2e.py — Locate constants block of the control driver
- edit_file: tests/e2e/run_control_e2e.py — Name the control fixture's declared steps
- edit_file: tests/e2e/run_control_e2e.py — Write the control fixture from its step constants
- read_file: tests/test_e2e.py — Read the imports to extend
- edit_file: tests/test_e2e.py — Add the helpers the proof-run tests need
- read_file: tests/test_e2e.py — Read the end of the file to append tests
- read_file: tests/test_e2e.py — See the final lines
- edit_file: tests/test_e2e.py — Add proof-run contract and reporting tests
- run: ['python3', '-m', 'unittest', 'tests.test_e2e.ProofRunContractTest', 'tests.test_e2e.ProofRunReportTest', '-v'] — Run the new proof-run tests
- run: ['grep', '-n', '^class \\|def test_a_contract', 'tests/test_adopt.py'] — Locate classes in the adoption tests
- run: ["grep", "-n", "def test_", "tests/test_adopt.py"] — List adoption tests
- run: ['grep', '-n', 'def test_', 'tests/test_adopt.py'] — List adoption tests
- read_file: tests/test_adopt.py — Read a nearby small adoption test for style
- edit_file: tests/test_adopt.py — Import the environment loader for the intake test
- read_file: tests/test_adopt.py — Locate insertion point after the local environment test
- edit_file: tests/test_adopt.py — Add the intake test for a contract without a unit-test step
- run: ['python3', '-m', 'unittest', 'tests.test_adopt.AdoptTest.test_a_contract_without_a_unit_test_step_is_accepted', '-v'] — Run the new adoption test
- edit_file: tests/test_adopt.py — Assert against the file that carries the repository summary
- run: ['python3', '-m', 'unittest', 'tests.test_adopt.AdoptTest.test_a_contract_without_a_unit_test_step_is_accepted', '-v'] — Rerun the new adoption test
- edit_file: tests/test_planner.py — Import the planner context for the environment assertion
- edit_file: tests/test_planner.py — Placeholder to locate the insertion point
- edit_file: tests/test_planner.py — Add the first-change planning test
- run: ['python3', '-m', 'unittest', 'tests.test_planner.PlannerTest.test_the_first_change_is_planned_without_a_unit_test_step', '-v'] — Run the new planner test
- edit_file: tests/test_task_qa.py — Locate the insertion point after the e2e failure test
- edit_file: tests/test_task_qa.py — Add the failing declared step test
- run: ['python3', '-m', 'unittest', 'tests.test_task_qa.TaskQATest.test_a_failing_declared_step_is_still_a_failure', '-v'] — Run the failing declared step test
- run: ['env', 'FORGEL_MODEL_MODE=script', 'PYTHONPATH=src', 'python3', 'tests/e2e/run_self_hosting_e2e.py'] — Verify the self-hosting run stays green after the report extraction
- run: ['python3', '-m', 'unittest', 'tests.test_e2e', 'tests.test_adopt', 'tests.test_planner', 'tests.test_task_qa', 'tests.test_environment'] — Run the modules this change touches
- run: ['grep', '-rn', 'declares `test`', 'docs', 'tests', 'README.md', 'CONTRIBUTING.md', 'PLAN.md'] — Find stale documentation of the removed test step
- edit_file: tests/e2e/README.md — Remove the stale unit-test step from the e2e gate description
- edit_file: tests/e2e/README.md — Remove the stale unit-test step from the e2e gate description
- run: ['python3', '-m', 'compileall', '-q', 'tests/e2e', 'tests/test_e2e.py', 'tests/test_adopt.py', 'tests/test_planner.py', 'tests/test_task_qa.py'] — Check the changed Python files compile
- read_file: tests/e2e/run_control_e2e.py — Review the control fixture writer
- read_file: tests/e2e/run_control_e2e.py — Review the control report function
- edit_file: tests/e2e/run_control_e2e.py — Keep the report header first and the inspected tree printed after it
- run: ['env', 'PYTHONPATH=src', 'python3', 'tests/e2e/run_control_e2e.py'] — Confirm the control run stays green after the ordering tweak
- run: ['python3', '-m', 'unittest', 'tests.test_e2e', 'tests.test_adopt', 'tests.test_planner', 'tests.test_task_qa'] — Final run of the modules this change touches
