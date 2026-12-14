# Agent Run: Plan a third task in the real release-session end-to-end scenario

- Task: `20261214000716_plan-a-third-task-in-the-real-release-se`
- Status: `done`
- Repository: `main`
- Steps: 105
- Finished: 2026-12-14T00:39:08+00:00

## Requirements

- see the task specification below

## Acceptance Criteria

- see the task specification below

## Constraints

- see the task specification below

## Assumptions

- The scenario already supplies the external model service's answers from outside the product, so a third planned task extends the answers already recorded rather than introducing a new mechanism.
- The release works its planned tasks through its own queue without declared dependencies between them, so the continuation past the second task follows from the release holding a third.
- The record of each step already names what was expected and what was observed; the third task's steps take the same form as the existing ones.
- The scenario's existing steps for sizing, roadmap, live answers, cancellation, requirement change, roadmap move, replan and stop stay as they are, and the three-task plan belongs to the release those steps already work.
- The three planned tasks are worked one per runtime cycle by the release's own queue, so the scenario starts the next cycle after each completion and never chooses which task runs; the judged order is the order the plan recorded.
- Because a run in which one of the three planned tasks is cancelled counts as a failure, the owner's cancel and requirement-change requests act on the work the replan creates; their behaviour and assertions are unchanged and only their place in the run moved after the three planned tasks.
- The independent review runs for the run's child processes through the product's own setting, and the reviewer's answers come from outside the product through the same file bridge as every other model answer.
- The fixture's release record stays at the product's own 'planned' state while its tasks are worked, so the continuation step judges that the release had not ended, still held the third task as its next work and took it up only after the second finished, instead of requiring a particular status word.
- The fixture's own environment gate is not part of these three tasks' checks: their own checks are the task test command each task reports, run by the product's QA stage in the fixture repository.

## Test Removals

- none

## Context

- Window limit: 1000000 tokens (usable 800000)
- Sessions: 1
- Handoffs: 0
- Model calls: 105
- Estimated input tokens (all calls): 10820709
- Provider input/output tokens: 14945978 / 72284
- Provider cache hit/miss tokens: 14814464 / 131514
- Estimated prompt at the end: 144227 tokens
- State: not needed

## Specification (`docs/program/specs/20261214000716_plan-a-third-task-in-the-real-release-se.md`)

# Task Spec: Plan a third task in the real release-session end-to-end scenario

## Document Information

| Field | Value |
|-------|-------|
| Feature | Plan a third task in the real release-session end-to-end scenario |
| Project | — |
| Task | `20261214000716_plan-a-third-task-in-the-real-release-se` |
| Plan | `20261213103833_size-a-large-product-request-by-volume-i` |
| Repository | `main` |
| Status | Specification |
| Version | 1.0.0 |
| Created | 2026-12-14T00:07:16+00:00 |
| Source | Plan `20261213103833_size-a-large-product-request-by-volume-i` |
| Author | Forgel requirements writer |

## Research

—

## Overview

The repository's real release-session end-to-end scenario does not currently prove that a release continues past extra planned work: the release it drives holds only the work the scenario already follows, so nothing in the run shows the product working a third planned task after the first two finish. The fixture work that adds a third planned task, a help screen naming what every command does, and follows all three tasks to completion belongs to this scenario alone and is covered by no other task's behaviour.

**Outcome:** The real release-session end-to-end scenario drives the product through a release whose plan holds three tasks, the third being the help screen that shows what every command does, and its recorded outcomes follow each of the three tasks until it reaches completion through the product's own checks and its independent review. The record shows the release still running after the second task and taking up the third, and a run that leaves any of the three tasks unfinished is reported as a failure.

## Product Intent

The owner needs a release that carries more planned work than its first two tasks to keep going and finish that work, proven on the real stack rather than asserted in text. This scenario is the evidence that the product, its runtime work loop and its own verification do exactly that.

## User Experience

The owner reads the outcome record of the release-session run and sees a plan of three tasks named in order, the third being the help screen that shows what every command does, then sees each of the three tasks worked and completed through the product's own checks and its independent review, with the release still running between the second and the third. Nothing is presented as skipped, and a run that stops after the second task is reported as a failure naming what is missing.

## Roadmap

—

## Goals

- Prove on the real stack that a release whose plan holds three tasks continues past the second and finishes the third.
- Make the release-session run record every one of the three planned tasks completing through the product's own checks and its independent review.
- Make a run that leaves one of the three planned tasks unfinished fail, with the missing behaviour named.
- Leave every other end-to-end gate and every named scenario of those gates unchanged in coverage.

## Non-Goals

- Changing product behaviour that the scenario merely exercises
- Adding a fourth planned task or a further release to the scenario
- Adding a new end-to-end gate or a new named scenario
- Changing any other end-to-end scenario, its steps or its recorded outcomes
- Changing release version, tag or publication policy
- Claiming the whole program end-to-end run inside this task

## User Decisions

| ID | Decision | Source |
|----|----------|--------|
| — | D-112: End-to-end verification is the real user experience on the full product stack; user behaviour is never replaced by a stub, fake screen, recorded transcript or simulated input, and a skipped end-to-end check is never a pass. | FORGEL.md, project product decisions |
| — | D-117: End-to-end tests follow the control layout and live in a dedicated area of the repository, separate from product code. | FORGEL.md, project product decisions |
| — | D-120: Review is the last stage; a task whose independent review passes is done, and there is no separate acceptance state or owner sign-off. | FORGEL.md, project product decisions |
| — | A task is proven by its repository's unit tests plus only the end-to-end commands and named scenarios its specification declares as affected; the release audit runs the full declared end-to-end set once. | FORGEL.md and AGENTS.md, Tests and End-to-End Verification Rules |

## Functional Requirements

- **FR-1**: The release-session end-to-end scenario drives a release whose plan holds three tasks; the third adds a help screen that shows what every command does, and the first two ask for work different both from it and from each other.
- **FR-2**: Each of the three planned tasks is stated to the product with enough detail that its own planning, work, verification and independent review take that task to completion without a person stepping in.
- **FR-3**: The scenario's recorded outcomes follow every one of the three planned tasks to the end of its life and record, for each of them, that the task's own checks passed and that its independent review passed.
- **FR-4**: The scenario's recorded outcomes show the release continuing past the second planned task — still running and taking up the third — instead of the release ending when the second task completes.
- **FR-5**: A run in which one of the three planned tasks does not reach completion is reported as a failure naming the behaviour that is missing; a step of the three is never recorded as skipped and a successful run never leaves one of the three without its result.
- **FR-6**: The change concerns only this scenario's own behaviour; every other declared end-to-end gate and every named scenario of those gates keeps its present coverage, with no step removed, weakened or reordered.
- **FR-7**: The scenario keeps exercising the real product locally — the real interactive session, the real runtime work loop and the real project records — with only the external model service's answers supplied from outside the product.
- **FR-8**: The three planned tasks are taken in the order the release's own queue decides; the scenario never chooses which task runs when.

## User Stories

- As the owner, I want the release-session run to plan three tasks and follow all three to completion so that I can rely on a release continuing past extra planned work.
- As the owner, I want a run that stops after the second task to be reported as a failure so that a half-proven release is never mistaken for a proven one.
- As the owner, I want the other gates to keep their coverage so that adding this proof does not silently change what they cover.

## Acceptance Criteria

- **AC-1**: In a successful run of the declared release-session end-to-end gate, the recorded outcomes of its steps show a release plan holding three tasks, the third being the help screen that shows what every command does, with the first two asking for work different from it and from each other.
- **AC-2**: In that run the recorded outcomes show each of the three planned tasks reaching completion through the product's own checks and its independent review, the third completing after the second, and show the release still running after the second task rather than ending with it.
- **AC-3**: A run in which one of the three planned tasks does not reach completion is reported as a failure naming the missing behaviour, no step of the three appears as skipped, and a run whose record shows the release ending at the second task counts as that failure.
- **AC-4**: Reading the change confirms that no other declared end-to-end gate and no named scenario of another gate lost a step, weakened a step or had its order changed.

## Work Packages

### 1. All requirements
- The release-session end-to-end scenario drives a release whose plan holds three tasks; the third adds a help screen that shows what every command does, and the first two ask for work different both from it and from each other.
- Each of the three planned tasks is stated to the product with enough detail that its own planning, work, verification and independent review take that task to completion without a person stepping in.
- The scenario's recorded outcomes follow every one of the three planned tasks to the end of its life and record, for each of them, that the task's own checks passed and that its independent review passed.
- The scenario's recorded outcomes show the release continuing past the second planned task — still running and taking up the third — instead of the release ending when the second task completes.
- A run in which one of the three planned tasks does not reach completion is reported as a failure naming the behaviour that is missing; a step of the three is never recorded as skipped and a successful run never leaves one of the three without its result.
- The change concerns only this scenario's own behaviour; every other declared end-to-end gate and every named scenario of those gates keeps its present coverage, with no step removed, weakened or reordered.
- The scenario keeps exercising the real product locally — the real interactive session, the real runtime work loop and the real project records — with only the external model service's answers supplied from outside the product.
- The three planned tasks are taken in the order the release's own queue decides; the scenario never chooses which task runs when.
- In a successful run of the declared release-session end-to-end gate, the recorded outcomes of its steps show a release plan holding three tasks, the third being the help screen that shows what every command does, with the first two asking for work different from it and from each other.
- In that run the recorded outcomes show each of the three planned tasks reaching completion through the product's own checks and its independent review, the third completing after the second, and show the release still running after the second task rather than ending with it.
- A run in which one of the three planned tasks does not reach completion is reported as a failure naming the missing behaviour, no step of the three appears as skipped, and a run whose record shows the release ending at the second task counts as that failure.
- Reading the change confirms that no other declared end-to-end gate and no named scenario of another gate lost a step, weakened a step or had its order changed.

## End-to-end Scope

—

## Scope Boundaries

- A release plan of three tasks in the release-session end-to-end scenario, the third of which adds a help screen telling the owner what every command does
- Task descriptions detailed enough that the product plans, works, verifies and reviews each of the three tasks to completion without a person stepping in
- Recorded outcomes that follow each of the three planned tasks to the end of its life and record its verification and review result
- Recorded outcomes that show the release continuing past the second task and taking up the third
- A failing report whenever one of the three planned tasks is left unfinished, naming the missing behaviour
- Leaving every other declared end-to-end gate and every named scenario of those gates as it is
- Changing product behaviour that the scenario merely exercises
- Adding a fourth planned task or a further release to the scenario
- Adding a new end-to-end gate or a new named scenario
- Changing any other end-to-end scenario, its steps or its recorded outcomes
- Changing release version, tag or publication policy
- Claiming the whole program end-to-end run inside this task

## Risks

- The scenario can look successful while its recorded outcomes stop at the second task, leaving the third planned but never worked — exactly the gap this task must close.
- The third task's recorded answers could be satisfied by repeating the second task's answers, producing a duplicate that passes without new work and leaving the continuation unproven.
- A longer run with one more task and one more independent review can exceed the time allowed for the gate, and a timeout could then be misread as a product defect.
- If the three tasks stopped being the product's own planning output, for instance by being placed into the plan directly, the continuation would prove nothing about the product.
- Editing the shared scenario can weaken or reorder the existing steps that the other gates rely on, so a regression could pass unnoticed elsewhere.

## Open Questions

- None.

## Assumptions

- The scenario already supplies the external model service's answers from outside the product, so a third planned task extends the answers already recorded rather than introducing a new mechanism.
- The release works its planned tasks through its own queue without declared dependencies between them, so the continuation past the second task follows from the release holding a third.
- The record of each step already names what was expected and what was observed; the third task's steps take the same form as the existing ones.
- The scenario's existing steps for sizing, roadmap, live answers, cancellation, requirement change, roadmap move, replan and stop stay as they are, and the three-task plan belongs to the release those steps already work.

## Related Documents

- tests/e2e/README.md
- environment.yaml
- docs/engine-behaviour.md
- FORGEL.md
- AGENTS.md

## Revision History

- 1.0.0 — initial specification: a three-task release plan with the help screen as the third task, all three tasks followed to completion, declared against the release-session end-to-end gate.
- 1.1.0 — rewritten after a respec issue: every requirement, acceptance criterion, constraint, goal, story and risk now states behaviour only, with no command, file path, tool name, variable, schema or runtime step, and the requirements and acceptance criteria are grouped into cohesive work packages whose acceptance totals fall within the package limit.


## Summary

The release-session scenario now drives a release whose plan holds three tasks and follows every one of them to the end of its life, proving the release continues past the second instead of ending with it.

What changed in `tests/e2e/run_release_session_e2e.py`:
- One source for the three planned tasks (`PLANNED`): the plan fixture is built from it, so the first task lists and runs every command, the second edits keybindings and the third adds the help screen that shows what every command does. The plan step now judges that the record holds exactly those three tasks in the plan's order, that the third is the help screen, and that the three requests differ from one another.
- The bridge answers the coding agent per planned task, keyed by the task id the plan recorded, so only the three planned tasks get work and the release's own queue decides which of them runs when. Each task writes its own file and reports its own `done` with its own test command, so its own checks actually run; a resumed task reports the work as done instead of writing it twice.
- The independent review is enabled for the run's child processes, and the reviewer's verdict is answered through the same file bridge, covering every acceptance criterion the task specification states (including a re-asked verdict).
- Three new judged steps follow each of the three planned tasks: it completes through its own checks (recorded QA status and per-check verdicts) and through its independent review (recorded review status). A further step shows the release had not ended after the second task, still held the third as its next work, and that the runtime took the third up only after the second finished, with the first two staying complete.
- The owner requests keep their behaviour; the move, roadmap-status and replan steps now run after the three tasks, and cancel/respec act on the work the replan creates, because none of the three planned tasks may be cancelled or left unfinished. Cancel starts the release's next cycle and drops the task that cycle took up.
- A run missing any of the three tasks is red, its step is reported with the observed state, and no step of the three can be recorded as skipped.

`tests/e2e/README.md` describes the gate's new step list and the failure rule; the `environment.yaml` comment describing the fifth gate is brought in line. `tests/test_e2e.py` gains unit tests: a run that stops after the second task is red and names the missing behaviours, the plan holds three tasks with the help screen third and distinct requests, each planned task answers with its own work, and the review verdict covers every acceptance criterion (including a re-asked one).

Evidence: the declared gate's own driver `python3 tests/e2e/run_release_session_e2e.py` ends "PASS release session e2e is green", with each of the three completion steps recording `done`, its own checks `pass` and its independent review `pass`, and the continuation step recording the release "rather than ended" while the runtime took the third task up after the second finished. `python3 -m unittest tests.test_e2e` passes (26 tests, 5 of them new). No other gate, scenario or their steps were touched.

## Files Changed

- `environment.yaml`
- `tests/e2e/README.md`
- `tests/e2e/run_release_session_e2e.py`
- `tests/test_e2e.py`

## Commands

- `["wc", "-l", "tests/e2e/run_release_session_e2e.py"]` → exit 0
- `["ls", "src/forgel"]` → exit 0
- `["grep", "-n", "Acceptance", "-A", "6", "src/forgel/spec_template.md"]` → exit 0
- `["grep", "-n", "-i", "release-session\\|release_session", "tests/e2e/README.md", "environment.yaml", "Makefile"]` → exit 0
- `["grep", "-rn", "run_release_session_e2e", "tests/", "--include=*.py"]` → exit 0
- `["grep", "-rn", "docker_runner", "src/forgel/"]` → exit 0
- `["grep", "-rn", "order=", "src/forgel/planner.py", "src/forgel/tasks.py"]` → exit 0
- `["grep", "-rn", "status.*=.*\"\\(planned\\|running\\|done\\|released\\|tagged\\|stopped\\|blocked\\)\"", "src/forgel/release.py", "src/forgel/release_train.py"]` → exit 0
- `["grep", "-rn", "RELEASED\\|STOPPED_RELEASE_STATUS\\|_STATUS = ", "src/forgel/release_train.py", "src/forgel/release.py"]` → exit 0
- `["grep", "-n", "# 1", "tests/e2e/run_release_session_e2e.py"]` → exit 0
- `["grep", "-n", "# [0-9]*\\.\\|^        # ", "tests/e2e/run_release_session_e2e.py"]` → exit 0
- `["python3", "-m", "py_compile", "tests/e2e/run_release_session_e2e.py"]` → exit 0
- `["grep", "-n", "coding_calls\\|coding_gate", "tests/e2e/run_release_session_e2e.py"]` → exit 1
- `["python3", "tests/e2e/run_release_session_e2e.py"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_e2e"]` → exit 1
- `["python3", "-m", "unittest", "tests.test_e2e.ReleaseSessionPlanTest", "tests.test_e2e.ReleaseSessionResultTest"]` → exit 0
- `["python3", "tests/e2e/run_release_session_e2e.py"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_e2e"]` → exit 0
- `["grep", "-n", "-A4", "^lint:", "Makefile"]` → exit 0
- `["python3", "-m", "compileall", "-q", "tests"]` → exit 0
- `["python3", "-m", "py_compile", "tests/e2e/run_release_session_e2e.py"]` → exit 0
- `["python3", "tests/e2e/run_release_session_e2e.py"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_e2e.ReleaseSessionPlanTest", "tests.test_e2e.ReleaseSessionResultTest"]` → exit 0
- `["grep", "-rln", "release session\\|release-session", "docs"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_e2e"]` → exit 0

## Final Test Output

```
..........................
----------------------------------------------------------------------
Ran 26 tests in 9.147s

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

- run: ['wc', '-l', 'tests/e2e/run_release_session_e2e.py'] — Check the size of the scenario file before reading it
- list_files — List the e2e area to see the scenario and its neighbours
- read_file: tests/e2e/run_release_session_e2e.py — Read the scenario's plan fixtures and structure
- bash: ls -la tests/e2e — List the e2e directory contents
- search_files: def |^STEP|steps\.(record|check|require)|_known_title|release tasks|help screen @ tests/e2e/run_release_session_e2e.py — Map the file's functions and step-recording points
- read_file: tests/e2e/run_release_session_e2e.py — Read the answer-bridge section of the scenario
- read_file: tests/e2e/run_release_session_e2e.py — Read the coding-agent answer section and child helpers
- read_file: tests/e2e/run_release_session_e2e.py — Read the report/prove section
- read_file: tests/e2e/run_release_session_e2e.py — Read the remaining steps
- search_files: FORGEL_TASK_REVIEW|task_review @ src/forgel — Find how the independent review stage is toggled and where it runs
- search_files: def _next_task|def pickup|pending.*status|def cycle|def once @ src/forgel — Find the runtime queue behaviour
- read_file: src/forgel/task_review.py — Understand the review stage and its recorded verdict
- read_file: src/forgel/task_review.py — Understand how the task result flows into QA and review
- read_file: src/forgel/task_review.py — Read how the review verdict is parsed and recorded
- search_files: ^SYSTEM_PROMPT|^RESEARCH_ACTIONS|def run_task_qa|^QA_|def _review_prompt @ src/forgel/task_review.py — Locate prompt constants used to route bridge answers
- read_file: src/forgel/task_review.py — Read the reviewer system prompt marker for bridge routing
- read_file: src/forgel/config.py — Check task_qa/task_review settings defaults
- run: ['ls', 'src/forgel'] — List engine modules
- read_file: src/forgel/task_review.py — Read the review prompt layout to build a matching verdict
- read_file: src/forgel/task_review.py — Read the review prompt body to locate acceptance criteria text
- search_files: def run_task_qa|checks|\"qa\"|status= @ src/forgel/task_qa.py — Understand what task QA records
- search_files: ^def |^    def  @ src/forgel/daemon.py — Map daemon structure
- read_file: src/forgel/daemon.py — Read where QA/review is invoked in the daemon cycle
- search_files: def replan_release|def replan @ src/forgel — Find the replan operation
- read_file: src/forgel/daemon.py — Read run_once to see task selection and cycle behaviour
- search_files: release_replan @ src/forgel — Find the replan implementation
- read_file: src/forgel/runtime_ops.py — Read what replan does to tasks and the release
- read_file: src/forgel/task_qa.py — Read run_task_qa to know what checks run in the fixture and what status results
- read_file: src/forgel/task_qa.py — See which checks QA builds from the task spec
- search_files: TASK: @ src/forgel/coding_agent.py — Find the task title marker in the coding prompt
- read_file: src/forgel/config.py — Check FORGEL_TASK_QA default
- read_file: src/forgel/coding_agent.py — Inspect the coding prompt header for the task title line
- run: ['grep', '-n', 'Acceptance', '-A', '6', 'src/forgel/spec_template.md'] — See how acceptance criteria are rendered in the generated spec
- search_files: def _completion_prompt|Uncommitted product files @ src/forgel/coding_agent.py — Confirm completion prompt shape used by the bridge
- read_file: src/forgel/daemon.py — Read the start of _run_task to see release status and task selection
- search_files: def eligible_pending_task|def recover_running|def waiting_pending @ src/forgel — Find task queue helpers
- read_file: src/forgel/release_train.py — Read the queue order for pending tasks
- read_file: src/forgel/tasks.py — Read how an interrupted running task is recovered
- search_files: test_command|"e2e"|checks @ src/forgel/specs.py — Confirm how the spec maps to the task record
- search_files: def schedule_key @ src/forgel/tasks.py — Confirm queue order follows the plan
- read_file: src/forgel/tasks.py — Read the queue schedule key
- read_file: src/forgel/specs.py — Read the task record created from the spec
- search_files: test_command @ src/forgel *.py — Trace the task test command into the task record
- read_file: src/forgel/coding_agent.py — Read how a done action's test_command and files are recorded
- run: ['grep', '-n', '-i', 'release-session\\|release_session', 'tests/e2e/README.md', 'environment.yaml', 'Makefile'] — Find where the release-session gate is declared and described
- read_file: tests/e2e/README.md — Read the e2e README description of the scenario
- read_file: environment.yaml — Read the declared e2e gates
- search_files: def docker_runner @ src/forgel/task_qa.py — Check whether QA might use Docker in this sandbox
- run: ['grep', '-rn', 'run_release_session_e2e', 'tests/', '--include=*.py'] — Find unit tests that reference this scenario
- read_file: tests/test_e2e.py — Read the unit test that guards the release-session driver
- run: ['grep', '-rn', 'docker_runner', 'src/forgel/'] — Locate docker_runner definition
- read_file: src/forgel/sandbox.py — Check when QA would use Docker
- read_file: tests/test_e2e.py — See how the driver is loaded and whether it is inspected
- read_file: tests/test_e2e.py — Read the driver-loading helper
- read_file: tests/test_e2e.py — Read the rest of the release-session result tests
- read_file: src/forgel/task_qa.py — Confirm the QA record structure and task status on pass
- edit_file: tests/e2e/run_release_session_e2e.py — Describe the three planned tasks in one place and build the plan from them
- edit_file: tests/e2e/run_release_session_e2e.py — State the changed coverage in the driver's own description
- read_file: tests/e2e/run_release_session_e2e.py — Locate the marker block before editing it
- edit_file: tests/e2e/run_release_session_e2e.py — Route the independent reviewer's request to the bridge
- read_file: src/forgel/task_review.py — Check what the reviewer's verdict parser requires
- read_file: tests/e2e/run_release_session_e2e.py — Locate _known_title to add the acceptance helpers beside it
- edit_file: tests/e2e/run_release_session_e2e.py — Add the acceptance helpers and per-task bridge state
- read_file: tests/e2e/run_release_session_e2e.py — Read the stop() method and the answer routing to update them
- edit_file: tests/e2e/run_release_session_e2e.py — Release every held turn when the run ends
- read_file: tests/e2e/run_release_session_e2e.py — Read the answer routing to replace the coding branch and add review
- edit_file: tests/e2e/run_release_session_e2e.py — Answer each planned task's work and the reviewer's verdict
- read_file: tests/e2e/run_release_session_e2e.py — Locate the child environment block
- read_file: tests/e2e/run_release_session_e2e.py — Read the full child environment dict
- edit_file: tests/e2e/run_release_session_e2e.py — Run the independent review of every planned task
- read_file: tests/e2e/run_release_session_e2e.py — Read the plan step and runtime start to restructure the steps
- run: ['grep', '-rn', 'order=', 'src/forgel/planner.py', 'src/forgel/tasks.py'] — Confirm plan tasks record their order
- read_file: src/forgel/planner.py — See the task fields created from a plan
- edit_file: tests/e2e/run_release_session_e2e.py — Judge the three-task plan and remember which tasks the run answers for
- run: ['grep', '-rn', 'status.*=.*"\\(planned\\|running\\|done\\|released\\|tagged\\|stopped\\|blocked\\)"', 'src/forgel/release.py', 'src/forgel/release_train.py'] — Find the release status vocabulary
- run: ['grep', '-rn', 'RELEASED\\|STOPPED_RELEASE_STATUS\\|_STATUS = ', 'src/forgel/release_train.py', 'src/forgel/release.py'] — Find release status constants
- read_file: tests/e2e/run_release_session_e2e.py — Read kept_step and the status step to insert the new steps
- edit_file: tests/e2e/run_release_session_e2e.py — Let the first planned task go on once the owner has written
- read_file: tests/e2e/run_release_session_e2e.py — Locate the point after the runtime start to add the record helpers
- edit_file: tests/e2e/run_release_session_e2e.py — Add shared record readers for the three planned-task steps
- read_file: tests/e2e/run_release_session_e2e.py — Find the end of kept_step to add the first-task step
- edit_file: tests/e2e/run_release_session_e2e.py — Follow the first planned task to its completion
- edit_file: tests/e2e/run_release_session_e2e.py — Name the planned tasks so every one of them is followed by id
- read_file: tests/e2e/run_release_session_e2e.py — Read the control step block to insert the new steps after it
- edit_file: tests/e2e/run_release_session_e2e.py — Follow the second and third planned tasks and prove the release continues
- edit_file: tests/e2e/run_release_session_e2e.py — Name the release states that end a release
- read_file: tests/e2e/run_release_session_e2e.py — Find the run-state declarations in prove
- read_file: tests/e2e/run_release_session_e2e.py — Read the prove locals to add the cycle holder
- edit_file: tests/e2e/run_release_session_e2e.py — Hold the iteration that works the third planned task
- read_file: tests/e2e/run_release_session_e2e.py — Read the remaining owner-request steps to reorder them
- read_file: tests/e2e/run_release_session_e2e.py — Read the cancel and respec blocks to relocate them
- edit_file: tests/e2e/run_release_session_e2e.py — Move the cancel and respec steps after the replan that creates their tasks
- edit_file: tests/e2e/run_release_session_e2e.py — Cancel and respec the work the replan created
- bash: grep -n "^        # [0-9]*\." tests/e2e/run_release_session_e2e.py — List the step comment numbering to fix duplicates
- run: ['grep', '-n', '# 1', 'tests/e2e/run_release_session_e2e.py'] — List step comment markers
- run: ['grep', '-n', '# [0-9]*\\.\\|^        # ', 'tests/e2e/run_release_session_e2e.py'] — List all step comment markers
- bash: echo ok — noop
- edit_file: tests/e2e/run_release_session_e2e.py — Renumber the second-task step
- edit_file: tests/e2e/run_release_session_e2e.py — Renumber the release-continuation step
- edit_file: tests/e2e/run_release_session_e2e.py — Renumber the third-task step
- edit_file: tests/e2e/run_release_session_e2e.py — Renumber the roadmap-move step
- edit_file: tests/e2e/run_release_session_e2e.py — Renumber the control-flow step
- edit_file: tests/e2e/run_release_session_e2e.py — Renumber the roadmap-status step
- edit_file: tests/e2e/run_release_session_e2e.py — Renumber the replan step
- edit_file: tests/e2e/run_release_session_e2e.py — Renumber the cancel step
- edit_file: tests/e2e/run_release_session_e2e.py — Renumber the respec step
- edit_file: tests/e2e/run_release_session_e2e.py — Renumber the stop step
- edit_file: tests/e2e/run_release_session_e2e.py — Renumber the compact step
- edit_file: tests/e2e/run_release_session_e2e.py — Renumber the multi-feature step
- run: ['python3', '-m', 'py_compile', 'tests/e2e/run_release_session_e2e.py'] — Check the edited driver compiles
- run: ['grep', '-n', 'coding_calls\\|coding_gate', 'tests/e2e/run_release_session_e2e.py'] — Check no stale references to the removed gate remain
- run: ['python3', 'tests/e2e/run_release_session_e2e.py'] — Run this gate's scenario to verify the change
- read_file: tests/e2e/run_release_session_e2e.py — Read the new coding/review methods to make the verdict module-level
- edit_file: tests/e2e/run_release_session_e2e.py — Move the review verdict out of the bridge so it can be tested directly
- edit_file: tests/e2e/run_release_session_e2e.py — Add the review verdict as a module-level function
- edit_file: tests/e2e/run_release_session_e2e.py — Route the reviewer to the module-level verdict
- edit_file: tests/e2e/run_release_session_e2e.py — State the continuation fact in terms of the release not ending
- edit_file: tests/e2e/run_release_session_e2e.py — Report the release state observed while the third task ran
- read_file: tests/test_e2e.py — Find the end of the release-session test class to add tests
- edit_file: tests/test_e2e.py — Add unit tests for the three-task plan and the failure report
- run: ['python3', '-m', 'unittest', 'tests.test_e2e'] — Run the unit tests of the e2e contract module
- edit_file: tests/e2e/run_release_session_e2e.py — Identify the help screen request precisely
- edit_file: tests/test_e2e.py — Match the test to the help screen's own request
- edit_file: tests/e2e/run_release_session_e2e.py — Identify the help screen request precisely
- run: ['python3', '-m', 'unittest', 'tests.test_e2e.ReleaseSessionPlanTest', 'tests.test_e2e.ReleaseSessionResultTest'] — Re-run the new and related unit tests
- edit_file: tests/e2e/README.md — Describe the scenario's three planned tasks and their completion
- edit_file: environment.yaml — Keep the environment contract's description of the gate accurate
- run: ['python3', 'tests/e2e/run_release_session_e2e.py'] — Re-run the scenario after the refinements
- run: ['python3', '-m', 'unittest', 'tests.test_e2e'] — Run the whole module that holds the new unit tests
- run: ['grep', '-n', '-A4', '^lint:', 'Makefile'] — Check the repository lint target
- run: ['python3', '-m', 'compileall', '-q', 'tests'] — Run the repository lint step for the tests tree
- read_file: tests/e2e/run_release_session_e2e.py — Review the new step block once more
- edit_file: tests/e2e/run_release_session_e2e.py — Say plainly that the release had not ended
- run: ['python3', '-m', 'py_compile', 'tests/e2e/run_release_session_e2e.py'] — Check the last edit compiles
- read_file: tests/e2e/run_release_session_e2e.py — Review the continuation step's detail text
- run: ['python3', 'tests/e2e/run_release_session_e2e.py'] — Final verification of the scenario end to end
- run: ['python3', '-m', 'unittest', 'tests.test_e2e.ReleaseSessionPlanTest', 'tests.test_e2e.ReleaseSessionResultTest'] — Confirm the new unit tests still pass with the final driver
- read_file: tests/e2e/run_release_session_e2e.py — Review the planned-task fixture block
- read_file: tests/e2e/README.md — Check the updated gate description reads correctly
- run: ['grep', '-rln', 'release session\\|release-session', 'docs'] — Check other documents that describe this gate
