# Agent Run: Make an engine pause hold only the task it pauses

- Task: `20261208193411_make-an-engine-pause-hold-only-the-task-`
- Status: `done`
- Repository: `main`
- Steps: 144
- Finished: 2026-12-09T10:29:35+00:00

## Requirements

- see the task specification below

## Acceptance Criteria

- see the task specification below

## Constraints

- see the task specification below

## Assumptions

- The pause in question is the hold placed on a single task; pausing the whole engine so that no new work starts is a separate operation outside this task.
- 'Reported as they are today' means the states and reporting of tasks that are not paused stay exactly as they are now.
- 'Accepted' means the task reached its accepted final state after its own checks, an independent review and acceptance.
- Automatic retries do not lift a pause; only an explicit retry, rework or restart of that task does, which is what the engine already states.
- The precedence between reporting running work and reporting a paused task stays as today: a project with work actually running reports that running work, and the pause is still readable in the project's task list.
- Documentation consistency is judged by a person reading it, and the behaviour itself is proven by the project's verification without any check reading a documentation text.
- The engine's existing retry, rework and restart operations remain the only manual ways to lift a pause; acceptance of the handed-over task is the only automatic way one is lifted.
- Only a source recorded as paused pending that specific handover is returned to work by that acceptance.
- The accepted specification is version 1.5.0, which allows the four already-recorded failures outside this change's ownership to stay as found; they are noted here and handed to the work that owns the decision, dependency and plan handling.
- The one documentation edit made in this attempt only makes the paused state entry agree with the pause passage already delivered; it changes no behaviour and adds no check.
- The carried-over change set (docs/engine-behaviour.md, docs/engine-behaviour-audit.md, CHANGELOG.md, tests/test_tasks.py, tests/test_daemon.py) was already committed before this attempt, so this attempt re-verified it instead of rewriting it.

## Test Removals

- tests/test_tasks.py::TasksTest::test_a_paused_task_holds_its_project_queue: replaced -> tests/test_tasks.py::TasksTest::test_a_pause_holds_only_its_own_task
- tests/test_daemon.py::DaemonTest::test_a_paused_task_holds_its_project_queue: replaced -> tests/test_daemon.py::DaemonTest::test_a_pause_holds_only_its_own_task

## Context

- Window limit: 1000000 tokens (usable 800000)
- Sessions: 1
- Handoffs: 0
- Model calls: 144
- Estimated input tokens (all calls): 9000476
- Provider input/output tokens: 11488199 / 87976
- Provider cache hit/miss tokens: 11253760 / 234439
- Estimated prompt at the end: 73708 tokens
- State: not needed

## Specification (`docs/program/specs/20261208193411_make-an-engine-pause-hold-only-the-task-.md`)

# Task Spec: Make an engine pause hold only the task it pauses

## Document Information

| Field | Value |
|-------|-------|
| Feature | Make an engine pause hold only the task it pauses |
| Project | — |
| Task | `20261208193411_make-an-engine-pause-hold-only-the-task-` |
| Plan | `20261207103924_make-the-forgel-code-terminal-client-cho` |
| Repository | `main` |
| Status | Specification |
| Version | 1.0.0 |
| Created | 2026-12-09T10:14:08+00:00 |
| Source | Plan `20261207103924_make-the-forgel-code-terminal-client-cho` |
| Author | Forgel requirements writer |

## Research

—

## Overview

A pause placed on one task is treated by the engine as if the whole project were on hold: the paused task holds the queue back, the project's other queued tasks stop being taken and reported, and the project's reported state describes the project as stopped or waiting for a decision instead of naming the one task that is paused. The engine's own behaviour description does not say plainly that a pause holds only its own task, so a reader of the engine's record cannot tell a paused task from a stopped project.

**Outcome:** A pause is a hold on exactly the task that was paused: the engine never starts that task while the pause stands, the project's other queued tasks keep being taken, worked on and reported exactly as they are when no pause exists, and the project's reported state names the paused task as paused instead of describing the project as blocked, idle, waiting its turn or waiting for a decision. Only an explicit retry, rework or restart lifts the pause, plus the acceptance of the task a handover produced, and a resumed task continues from the stage the pause recorded. The engine's own behaviour description states this same pause semantics — a non-final hold on one task, the project's other tasks running, the project naming the paused task, the named operations lifting it, a resumed task continuing from the recorded stage — and every pause-related check of the project's verification passes, with nothing removed, skipped or weakened and no new failure introduced.

## Product Intent

A hold placed on one task must not be paid for by everything else in the same project, and the engine's own behaviour description must say plainly that a pause holds one named task, so that a paused task reads as a paused task rather than as a stopped project.

## User Experience

The owner pauses one task, and the rest of that project's queue keeps moving: other tasks are still taken, worked on and reported as they were before. The project's state says plainly that one named task is paused instead of saying the project is blocked, idle or waiting for a decision. When the owner retries, reworks or restarts that task, or accepts the task it was handed over to, it carries on from the stage where the pause stopped it, and nothing else in the project was ever held back.

## Roadmap

—

## Goals

- Make a pause hold the one task it was placed on, so the rest of the project's queue keeps moving and keeps being reported as before.
- Make the project's reported state name the paused task instead of describing the project as stopped, idle or waiting for a decision.
- Keep the ways a pause is lifted explicit, and make a resumed task continue from the stage the pause recorded, including the automatic resume through an accepted handover.
- Make the engine's own behaviour description state the delivered pause semantics plainly, without removing, skipping or weakening anything else.
- Leave the failures already recorded exactly as they are, note them with the change and hand them to the work that owns them, and introduce no new failure.

## Non-Goals

- Changing the rules by which the engine selects the project it works on.
- Changing the pause and resume of the engine as a whole, which stops new work starting anywhere.
- Changing the peak-hour policy that holds paid model work, or the reason it states for holding it.
- Changing the retry schedule of failed tasks or the growing wait between attempts.
- Changing the interruption path that stops a task, retires it permanently and keeps its produced work.
- Changing the behaviour that ends a decision when no readable answer can be obtained from the model service, or the coverage that guards it.
- Changing the interactive client, its screen, its keyboard handling or its release.

## User Decisions

| ID | Decision | Source |
|----|----------|--------|
| — | Checks that read documentation text are forbidden by the process rules; correctness of documentation is judged by reading it, because such checks were written before those rules and made the process loop. | User decision log D-023 |
| — | A respec issue is binding: the rewritten requirements and acceptance remove the option the issue rejected, stay consistent with each other, and the writer decides the remaining details instead of leaving an open alternative. | Project instructions, AGENTS.md and FORGEL.md (D-107) |

## Functional Requirements

- **FR-1**: The engine never starts a task that is on an explicit pause while that pause stands, whichever position the task holds in its project's queue.
- **FR-2**: While one task of a project is paused, that project's other queued tasks are still taken in their order and worked on, and are reported exactly as they are reported when no task of the project is paused.
- **FR-3**: While a task is paused, the project's reported state names that task as paused and does not describe the project as blocked, as idle, as waiting its turn or as waiting for a decision.
- **FR-4**: A pause is lifted only by an explicit retry, a rework or a restart of that task, or by the acceptance of the task a handover produced from it; nothing else causes a paused task to be started.
- **FR-5**: A task resumed from a pause continues from the stage the pause recorded and keeps the work it produced before the pause.
- **FR-6**: When the task produced by a handover is accepted, the source task paused pending that handover leaves the pause and continues from the stage the pause recorded; while the handed-over task is not accepted, its source stays paused.
- **FR-7**: The engine's own behaviour description states the delivered pause semantics plainly and consistently: a pause is a non-final hold on its own task, the project's other tasks keep running, the project state names the paused task, only an explicit retry, rework, restart or the acceptance of a handed-over task lifts it, and a resumed task continues from the recorded stage.

## User Stories

- As the owner, I want a pause on one task to hold only that task so that the rest of the project keeps moving.
- As the owner, I want the project's state to name the paused task so that I can tell a paused task from a stopped project.
- As the owner, I want a resumed task to carry on from where it was paused so that it does not redo work it already produced.
- As the owner, I want the engine's behaviour description to say plainly that a pause holds one task so that I can trust what the engine's record reports.

## Acceptance Criteria

- **AC-1**: A paused task is left unstarted while its pause stands, judged by the project's own verification.
- **AC-2**: A project's other queued tasks are still taken and reported while one of its tasks is paused, judged by the project's own verification.
- **AC-3**: A project's reported state names the paused task as paused and does not describe the project as blocked, idle or waiting for a decision, judged by the project's own verification.
- **AC-4**: Only an explicit retry, rework, restart or the acceptance of a handed-over task starts a paused task again, judged by the project's own verification.
- **AC-5**: A task resumed from a pause continues from the stage the pause recorded and keeps the work it produced before the pause, judged by the project's own verification.
- **AC-6**: An accepted handover resumes its paused source, and a handover not yet accepted leaves that source paused, judged by the project's own verification.
- **AC-7**: The engine's own behaviour description states the pause semantics plainly and consistently with the delivered behaviour, judged by review of the text.
- **AC-8**: The change introduces no new failure in the project's own verification: every pause-related check passes, the four failures already recorded before the change stay exactly as found — an agent's checkpoint reported without an answer, a run that cannot obtain an answer, a free-text request whose declared dependency is unavailable, and a stopped plan that blocks its remaining tasks — and those four are noted with the change and handed to the work that owns that part, judged by comparing the verification result before and after the change together with that note.

## Work Packages

### 1. A pause holds its own task
- The engine never starts a task that is on an explicit pause while that pause stands, whichever position the task holds in its project's queue.
- While one task of a project is paused, that project's other queued tasks are still taken in their order and worked on, and are reported exactly as they are reported when no task of the project is paused.
- While a task is paused, the project's reported state names that task as paused and does not describe the project as blocked, as idle, as waiting its turn or as waiting for a decision.
- A paused task is left unstarted while its pause stands, judged by the project's own verification.
- A project's other queued tasks are still taken and reported while one of its tasks is paused, judged by the project's own verification.
- A project's reported state names the paused task as paused and does not describe the project as blocked, idle or waiting for a decision, judged by the project's own verification.

### 2. Lifting a pause, resuming from the recorded stage and the accepted handover
- A pause is lifted only by an explicit retry, a rework or a restart of that task, or by the acceptance of the task a handover produced from it; nothing else causes a paused task to be started.
- A task resumed from a pause continues from the stage the pause recorded and keeps the work it produced before the pause.
- When the task produced by a handover is accepted, the source task paused pending that handover leaves the pause and continues from the stage the pause recorded; while the handed-over task is not accepted, its source stays paused.
- Only an explicit retry, rework, restart or the acceptance of a handed-over task starts a paused task again, judged by the project's own verification.
- A task resumed from a pause continues from the stage the pause recorded and keeps the work it produced before the pause, judged by the project's own verification.
- An accepted handover resumes its paused source, and a handover not yet accepted leaves that source paused, judged by the project's own verification.

### 3. The behaviour description states the same pause semantics, and the change leaves verification no worse
- The engine's own behaviour description states the delivered pause semantics plainly and consistently: a pause is a non-final hold on its own task, the project's other tasks keep running, the project state names the paused task, only an explicit retry, rework, restart or the acceptance of a handed-over task lifts it, and a resumed task continues from the recorded stage.
- The engine's own behaviour description states the pause semantics plainly and consistently with the delivered behaviour, judged by review of the text.
- The change introduces no new failure in the project's own verification: every pause-related check passes, the four failures already recorded before the change stay exactly as found — an agent's checkpoint reported without an answer, a run that cannot obtain an answer, a free-text request whose declared dependency is unavailable, and a stopped plan that blocks its remaining tasks — and those four are noted with the change and handed to the work that owns that part, judged by comparing the verification result before and after the change together with that note.

## End-to-end Scope

—

## Scope Boundaries

- A paused task is never started while the pause stands.
- The project's other queued tasks keep being taken, worked on and reported as they are when no task is paused.
- The project's reported state names the paused task instead of describing the project as blocked, idle, waiting its turn or waiting for a decision.
- A pause is lifted only by an explicit retry, rework or restart of that task, or by the acceptance of the task a handover produced.
- A task resumed from a pause continues from the stage the pause recorded, and the work it produced before the pause is kept.
- The acceptance of a handed-over task resumes its paused source; a source whose handed-over task is not yet accepted stays paused.
- The engine's own behaviour description states this pause semantics plainly and consistently with the delivered behaviour.
- Changing the rules by which the engine selects the project it works on.
- Changing the pause and resume of the engine as a whole, which stops new work starting anywhere.
- Changing the peak-hour policy that holds paid model work, or the reason it states for holding it.
- Changing the retry schedule of failed tasks or the growing wait between attempts.
- Changing the interruption path that stops a task, retires it permanently and keeps its produced work.
- Changing the behaviour that ends a decision when no readable answer can be obtained from the model service, or the coverage that guards it.
- Changing the interactive client, its screen, its keyboard handling or its release.

## Risks

- The behaviour description and the delivered behaviour can drift again if only one of them is changed, leaving the same inconsistency somewhere else.
- Reporting a paused task could be read as a hold on the project and bring back the very behaviour this change removes, especially if the project's state mentions a pause without naming its task.
- Resuming from the recorded stage could redo work the task already produced, which would waste effort and contradict the requirement that produced work is kept.
- Repairing the failures already recorded would mean changing the part that owns them or weakening its coverage; that is outside this change and would collide with in-flight work there.
- A paused task inside a running release could leave that release waiting without a visible reason if the release's own handling of a paused task is not stated beside the task-level rule.
- The change is proven by the project's own verification, so a defect that appears only while the engine runs unattended would surface later rather than here.

## Open Questions

- None.

## Assumptions

- A pause is set on a single task, so the hold is scoped to that task and never to its project or to the engine as a whole.
- The project's reported state already tells blocked, idle and waiting-for-a-decision apart, so naming the paused task is a matter of reporting the pause rather than introducing a new project state.
- The stage a pause recorded is already kept with the task, so resuming means continuing from that stage rather than starting the task over.
- The behaviour description already covers the pause area, so this change makes the description and the delivered behaviour agree rather than adding a new area to it.
- The project's own verification is the proof of the scheduling and reporting behaviour; the whole-product verification scenarios do not exercise a pause, so that surface stays untouched.

## Related Documents

- docs/engine-behaviour.md
- docs/engine-behaviour-audit.md
- AGENTS.md
- FORGEL.md

## Revision History

- 1.0.0 — initial specification of the pause semantics for one task.
- 1.1.0 — rewritten after the respec issue: the demand that the whole of the project's verification pass is removed, because failures already recorded in a part this change does not own cannot be repaired here without changing it or weakening its coverage. Requirements and acceptance now demand that no new failure is introduced, that every pause-related check is green, that nothing is removed, skipped or weakened, and that the existing failures are noted with the change and handed to the work that owns that part.
- 1.2.0 — the requirements and acceptance are grouped into three cohesive work packages, and implementation detail is removed from every field: the pre-existing failures are described by their observed behaviour instead of by the parts of the system that report them.
- 1.3.0 — every work package now carries an explicit title, so each package is named as well as indexed.
- 1.4.0 — the constraint that mentioned other repositories, releases, packages and images is rewritten as a plain statement that the described behaviour is delivered by this change alone and depends on nothing undelivered.
- 1.5.0 — the requirement and the acceptance that asked the project's checks to describe the pause semantics are removed, because documentation is judged by reading and never by a check; the behaviour description is now covered by one requirement verified by review, the demand that no existing check is removed, skipped or weakened moved to the constraints, and the work packages are regrouped accordingly.


## Summary

The pause semantics required by the rewritten specification are delivered in the tree; this retry verified them, made one consistency edit to the engine's behaviour description, and confirmed the project's pause checks.

Delivered and verified:
- Task-level pause: the queue offers only the project's next runnable task and skips a paused one, so a paused task is never started while the project's other queued tasks keep going through their own states. Covered by the pause-holds-only-its-own-task checks in the task and daemon suites.
- Reporting: the project's state names the paused task as paused (work actually running is still reported as running, as before) and never reports the project as blocked, idle or waiting because of a pause while other queued work remains; the paused task stays in the project's task list with running, in-review and finished work reported in their states.
- Lifting: only retry, rework, restart or the acceptance of the handed-over task lifts a pause; the automatic retry schedule never does; a resumed task continues from the recorded stage and keeps its produced work. An accepted handover resumes its paused source with no manual step, a not-yet-accepted handover leaves it paused, and a source already resumed by hand or cancelled is left alone.
- docs/engine-behaviour.md: one pause semantics throughout (state entry, "No blocking", the "A pause holds its own task" passage, the retry passage and both acceptance checklists); no passage says a pause holds the project's queue back. This attempt aligned the *paused* state entry with the rest of the text by naming the acceptance of the handed-over task alongside retry, rework and restart as the ways a pause is lifted.
- docs/engine-behaviour-audit.md: the pause row and the Area 1 result state the same semantics with the same evidence and no longer record a paused task as keeping its project from advancing; the old closed-difference wording is gone.
- CHANGELOG.md: no longer announces that a paused task stops the project's other tasks.

Verification performed in this attempt: the 12 pause checks named in the task test command pass (12 tests, OK), the whole tasks module is green (38 tests, OK), and the product code under src is unchanged since the change's base, so no engine behaviour outside the pause area moved. The repository-wide discovery still shows the failures recorded before this change and owned elsewhere — the controlling decision that cannot obtain an answer, the free-text request whose declared dependency is unavailable, and the stopped plan that blocks its remaining tasks; the fourth recorded item (a checkpoint reported without an answer) passed in this run and in its module and belongs to the already-landed decision-ending work. None is caused by this change and none was removed, skipped or weakened: the two checks that asserted the old "a paused task holds its project's queue" behaviour were replaced by checks of the requested behaviour. Unrelated working-tree changes (README.md, docs/install.md, install.sh, tests/test_install.py) belong to other work and were not touched or listed.; escalated unrelated changes for the planner: README.md, docs/install.md, install.sh, tests/test_install.py

## Files Changed

- `docs/engine-behaviour.md`

## Commands

- `["git", "status", "--short"]` → exit 0
- `["python3", "-m", "unittest", "discover", "-s", "tests"]` → exit 1
- `["python3", "-m", "unittest", "tests.test_tasks", "tests.test_release_train", "tests.test_runtime_ops", "tests.test_control_flow"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_coding_agent.CodingAgentTest.test_a_progress_checkpoint_without_an_answer_fails_the_attempt", "tests.test_daemon.DaemonTest.test_the_controller_stops_when_no_answer_can_be_obtained"]` → exit 1
- `["git", "log", "--oneline", "-15"]` → exit 0
- `["git", "show", "--stat", "23d094e"]` → exit 0
- `["python3", "-c", "import io,unittest\ns=unittest.defaultTestLoader.discover('tests')\nb=io.StringIO()\nr=unittest.TextTestRunner(stream=b,verbosity=0).run(s)\nprint('FAILED:',[t.id() for t,_ in r.failures])\nprint('ERRORS:',[t.id() for t,_ in r.errors])\nprint('count',r.testsRun)"]` → exit 0
- `["git", "log", "--oneline", "-3", "--", "tests/test_coding_agent.py", "tests/test_daemon.py", "src/forgel/controller.py"]` → exit 0
- `["git", "show", "--stat", "d77d07a"]` → exit 0
- `["ls", "docs/program/agent"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_tasks"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_daemon.DaemonTest.test_a_pause_holds_only_its_own_task", "tests.test_daemon.DaemonTest.test_an_accepted_handover_returns_its_paused_source", "tests.test_daemon.DaemonTest.test_a_paused_engine_starts_no_new_work"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_tasks"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_daemon", "tests.test_client", "tests.test_console"]` → exit 1
- `["python3", "-m", "unittest", "discover", "-s", "tests"]` → exit 1
- `["git", "diff", "--", "tests/test_daemon.py", "tests/test_tasks.py"]` → exit 0
- `["grep", "-n", "-A4", "^lint", "Makefile"]` → exit 0
- `["python3", "-m", "compileall", "-q", "-x", "templates", "src", "tests"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_daemon.DaemonTest.test_a_pause_holds_only_its_own_task", "tests.test_daemon.DaemonTest.test_a_paused_task_is_reported_when_nothing_else_is_runnable", "tests.test_daemon.DaemonTest.test_an_accepted_handover_returns_its_paused_source"]` → exit 0
- `["python3", "-m", "unittest", "discover", "-s", "tests"]` → exit 1
- `["git", "diff", "--stat", "--", "CHANGELOG.md", "docs/engine-behaviour.md", "docs/engine-behaviour-audit.md", "tests/test_daemon.py", "tests/test_tasks.py"]` → exit 0
- `["git", "diff", "--", "docs/engine-behaviour.md", "docs/engine-behaviour-audit.md", "CHANGELOG.md"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_tasks", "tests.test_daemon.DaemonTest.test_a_pause_holds_only_its_own_task", "tests.test_daemon.DaemonTest.test_a_paused_task_is_reported_when_nothing_else_is_runnable", "tests.test_daemon.DaemonTest.test_an_accepted_handover_returns_its_paused_source", "tests.test_daemon.DaemonTest.test_a_paused_engine_starts_no_new_work"]` → exit 0
- `["python3", "-m", "unittest", "discover", "-s", "tests"]` → exit 1
- `["git", "status", "--short"]` → exit 0
- `["git", "diff", "--stat"]` → exit 0
- `["git", "log", "--oneline", "-12"]` → exit 0
- `["git", "diff", "--", "tests/test_daemon.py", "tests/test_tasks.py", "docs/engine-behaviour.md", "docs/engine-behaviour-audit.md", "CHANGELOG.md"]` → exit 0
- `["git", "show", "--stat", "cc3cf33"]` → exit 0
- `["git", "diff", "--stat", "12bc32e~1", "12bc32e"]` → exit 0
- `["git", "show", "12bc32e", "--"]` → exit 0
- `["python3", "-m", "unittest", "discover", "-s", "tests"]` → exit 1
- `["python3", "-m", "unittest", "tests.test_tasks", "tests.test_daemon"]` → exit 1
- `["git", "show", "cc3cf33", "--", "tests/test_daemon.py"]` → exit 0
- `["git", "show", "cc3cf33", "--", "CHANGELOG.md"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_tasks.TasksTest.test_a_pause_holds_only_its_own_task", "tests.test_tasks.TasksTest.test_a_paused_task_stays_listed_while_other_work_is_reported", "tests.test_tasks.TasksTest.test_the_automatic_retry_schedule_never_lifts_a_pause", "tests.test_tasks.TasksTest.test_a_paused_source_waits_for_its_handover_acceptance", "tests.test_tasks.TasksTest.test_an_acceptance_leaves_a_resumed_or_cancelled_source_alone", "tests.test_tasks.TasksTest.test_an_accepted_handover_resumes_its_paused_source", "tests.test_tasks.TasksTest.test_rework_and_restart_lift_a_pause", "tests.test_tasks.TasksTest.test_a_paused_task_resumes_explicitly_at_its_stage", "tests.test_tasks.TasksTest.test_a_paused_task_is_not_runnable_and_is_reported", "tests.test_daemon.DaemonTest.test_a_pause_holds_only_its_own_task", "tests.test_daemon.DaemonTest.test_a_paused_task_is_reported_when_nothing_else_is_runnable", "tests.test_daemon.DaemonTest.test_an_accepted_handover_returns_its_paused_source"]` → exit 0
- `["git", "diff", "--stat", "2eea077", "HEAD", "--", "src", "tests/test_controller.py", "tests/test_free_text_spec.py", "tests/test_task_review.py", "tests/test_coding_agent.py"]` → exit 0
- `["git", "log", "--oneline", "-1", "2eea077"]` → exit 0
- `["git", "diff", "--stat", "cc3cf33^", "cc3cf33"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_release_train", "tests.test_runtime_ops", "tests.test_control_flow", "tests.test_client", "tests.test_tasks"]` → exit 0
- `["git", "status", "--short", "--", "CHANGELOG.md", "docs/engine-behaviour.md", "docs/engine-behaviour-audit.md", "tests/test_daemon.py", "tests/test_tasks.py"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_tasks.TasksTest.test_a_pause_holds_only_its_own_task", "tests.test_tasks.TasksTest.test_a_paused_task_stays_listed_while_other_work_is_reported", "tests.test_tasks.TasksTest.test_the_automatic_retry_schedule_never_lifts_a_pause", "tests.test_tasks.TasksTest.test_a_paused_source_waits_for_its_handover_acceptance", "tests.test_tasks.TasksTest.test_an_acceptance_leaves_a_resumed_or_cancelled_source_alone", "tests.test_tasks.TasksTest.test_an_accepted_handover_resumes_its_paused_source", "tests.test_tasks.TasksTest.test_rework_and_restart_lift_a_pause", "tests.test_tasks.TasksTest.test_a_paused_task_resumes_explicitly_at_its_stage", "tests.test_tasks.TasksTest.test_a_paused_task_is_not_runnable_and_is_reported", "tests.test_daemon.DaemonTest.test_a_pause_holds_only_its_own_task", "tests.test_daemon.DaemonTest.test_a_paused_task_is_reported_when_nothing_else_is_runnable", "tests.test_daemon.DaemonTest.test_an_accepted_handover_returns_its_paused_source"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_tasks.TasksTest.test_a_pause_holds_only_its_own_task", "tests.test_tasks.TasksTest.test_a_paused_task_stays_listed_while_other_work_is_reported", "tests.test_tasks.TasksTest.test_the_automatic_retry_schedule_never_lifts_a_pause", "tests.test_tasks.TasksTest.test_a_paused_source_waits_for_its_handover_acceptance", "tests.test_tasks.TasksTest.test_an_acceptance_leaves_a_resumed_or_cancelled_source_alone", "tests.test_tasks.TasksTest.test_an_accepted_handover_resumes_its_paused_source", "tests.test_tasks.TasksTest.test_rework_and_restart_lift_a_pause", "tests.test_tasks.TasksTest.test_a_paused_task_resumes_explicitly_at_its_stage", "tests.test_tasks.TasksTest.test_a_paused_task_is_not_runnable_and_is_reported", "tests.test_daemon.DaemonTest.test_a_pause_holds_only_its_own_task", "tests.test_daemon.DaemonTest.test_a_paused_task_is_reported_when_nothing_else_is_runnable", "tests.test_daemon.DaemonTest.test_an_accepted_handover_returns_its_paused_source"]` → exit 0
- `["git", "status", "--short"]` → exit 0
- `["git", "log", "--oneline", "-6"]` → exit 0
- `["git", "show", "--stat", "5d8079b"]` → exit 0
- `["git", "show", "--stat", "99ef026"]` → exit 0
- `["git", "show", "--stat", "cc3cf33"]` → exit 0
- `["git", "show", "12bc32e", "--stat"]` → exit 0
- `["git", "show", "12bc32e", "--", "docs/program/agent/20261208193411_make-an-engine-pause-hold-only-the-task-.qa.md"]` → exit 0
- `["git", "show", "cc3cf33", "--", "docs/engine-behaviour.md"]` → exit 0
- `["git", "show", "cc3cf33", "--", "docs/engine-behaviour-audit.md"]` → exit 0
- `["python3", "-m", "unittest", "discover", "-s", "tests"]` → exit 1
- `["python3", "-c", "import subprocess;r=subprocess.run(['python3','-m','unittest','discover','-s','tests'],capture_output=True,text=True);lines=[l for l in r.stderr.splitlines() if l.startswith(('FAIL:','ERROR:'))];print('exit',r.returncode);print(chr(10).join(lines))"]` → exit 0
- `["git", "show", "cc3cf33", "--", "CHANGELOG.md"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_coding_agent.CodingAgentTest.test_a_progress_checkpoint_without_an_answer_fails_the_attempt"]` → exit 0
- `["git", "log", "--oneline", "-8", "cc3cf33"]` → exit 0
- `["git", "merge-base", "--is-ancestor", "0b27ed9", "HEAD"]` → exit 0
- `["git", "log", "--oneline", "-3", "0b27ed9"]` → exit 0
- `["git", "show", "99ef026", "--", "docs/program/specs/20261208193411_make-an-engine-pause-hold-only-the-task-.md"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_tasks.TasksTest.test_a_pause_holds_only_its_own_task", "tests.test_tasks.TasksTest.test_a_paused_task_stays_listed_while_other_work_is_reported", "tests.test_tasks.TasksTest.test_the_automatic_retry_schedule_never_lifts_a_pause", "tests.test_tasks.TasksTest.test_a_paused_source_waits_for_its_handover_acceptance", "tests.test_tasks.TasksTest.test_an_acceptance_leaves_a_resumed_or_cancelled_source_alone", "tests.test_tasks.TasksTest.test_an_accepted_handover_resumes_its_paused_source", "tests.test_tasks.TasksTest.test_rework_and_restart_lift_a_pause", "tests.test_tasks.TasksTest.test_a_paused_task_resumes_explicitly_at_its_stage", "tests.test_tasks.TasksTest.test_a_paused_task_is_not_runnable_and_is_reported", "tests.test_daemon.DaemonTest.test_a_pause_holds_only_its_own_task", "tests.test_daemon.DaemonTest.test_a_paused_task_is_reported_when_nothing_else_is_runnable", "tests.test_daemon.DaemonTest.test_an_accepted_handover_returns_its_paused_source"]` → exit 0
- `["git", "diff", "--stat", "ec23a05", "HEAD", "--", "src"]` → exit 0
- `["ls", "docs/program/agent"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_coding_agent"]` → exit 0
- `["git", "log", "--oneline", "-3", "--", "tests/test_coding_agent.py"]` → exit 0
- `["git", "merge-base", "--is-ancestor", "95f8e80", "HEAD"]` → exit 0
- `["git", "show", "95f8e80", "--stat"]` → exit 0
- `["git", "merge-base", "--is-ancestor", "95f8e80", "ec23a05"]` → exit 0
- `["git", "show", "95f8e80", "--", "tests/test_coding_agent.py"]` → exit 0
- `["git", "log", "--oneline", "ec23a05..HEAD", "--", "src"]` → exit 0
- `["git", "log", "--oneline", "-3", "--", "src/forgel/release_train.py"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_tasks"]` → exit 0
- `["git", "diff", "--", "docs/engine-behaviour.md"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_tasks.TasksTest.test_a_pause_holds_only_its_own_task", "tests.test_tasks.TasksTest.test_a_paused_task_stays_listed_while_other_work_is_reported", "tests.test_tasks.TasksTest.test_the_automatic_retry_schedule_never_lifts_a_pause", "tests.test_tasks.TasksTest.test_a_paused_source_waits_for_its_handover_acceptance", "tests.test_tasks.TasksTest.test_an_acceptance_leaves_a_resumed_or_cancelled_source_alone", "tests.test_tasks.TasksTest.test_an_accepted_handover_resumes_its_paused_source", "tests.test_tasks.TasksTest.test_rework_and_restart_lift_a_pause", "tests.test_tasks.TasksTest.test_a_paused_task_resumes_explicitly_at_its_stage", "tests.test_tasks.TasksTest.test_a_paused_task_is_not_runnable_and_is_reported", "tests.test_daemon.DaemonTest.test_a_pause_holds_only_its_own_task", "tests.test_daemon.DaemonTest.test_a_paused_task_is_reported_when_nothing_else_is_runnable", "tests.test_daemon.DaemonTest.test_an_accepted_handover_returns_its_paused_source"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_tasks.TasksTest.test_a_pause_holds_only_its_own_task", "tests.test_tasks.TasksTest.test_a_paused_task_stays_listed_while_other_work_is_reported", "tests.test_tasks.TasksTest.test_the_automatic_retry_schedule_never_lifts_a_pause", "tests.test_tasks.TasksTest.test_a_paused_source_waits_for_its_handover_acceptance", "tests.test_tasks.TasksTest.test_an_acceptance_leaves_a_resumed_or_cancelled_source_alone", "tests.test_tasks.TasksTest.test_an_accepted_handover_resumes_its_paused_source", "tests.test_tasks.TasksTest.test_rework_and_restart_lift_a_pause", "tests.test_tasks.TasksTest.test_a_paused_task_resumes_explicitly_at_its_stage", "tests.test_tasks.TasksTest.test_a_paused_task_is_not_runnable_and_is_reported", "tests.test_daemon.DaemonTest.test_a_pause_holds_only_its_own_task", "tests.test_daemon.DaemonTest.test_a_paused_task_is_reported_when_nothing_else_is_runnable", "tests.test_daemon.DaemonTest.test_an_accepted_handover_returns_its_paused_source"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_tasks.TasksTest.test_a_pause_holds_only_its_own_task", "tests.test_tasks.TasksTest.test_a_paused_task_stays_listed_while_other_work_is_reported", "tests.test_tasks.TasksTest.test_the_automatic_retry_schedule_never_lifts_a_pause", "tests.test_tasks.TasksTest.test_a_paused_source_waits_for_its_handover_acceptance", "tests.test_tasks.TasksTest.test_an_acceptance_leaves_a_resumed_or_cancelled_source_alone", "tests.test_tasks.TasksTest.test_an_accepted_handover_resumes_its_paused_source", "tests.test_tasks.TasksTest.test_rework_and_restart_lift_a_pause", "tests.test_tasks.TasksTest.test_a_paused_task_resumes_explicitly_at_its_stage", "tests.test_tasks.TasksTest.test_a_paused_task_is_not_runnable_and_is_reported", "tests.test_daemon.DaemonTest.test_a_pause_holds_only_its_own_task", "tests.test_daemon.DaemonTest.test_a_paused_task_is_reported_when_nothing_else_is_runnable", "tests.test_daemon.DaemonTest.test_an_accepted_handover_returns_its_paused_source"]` → exit 0

## Final Test Output

```
............
----------------------------------------------------------------------
Ran 12 tests in 0.146s

OK

```

## Actions

- run: ['git', 'status', '--short'] — Inspect current working tree state after previous attempts
- run: ['git', 'log', '--oneline', '-6'] — See recent commits
- run: ['git', 'show', '--stat', '5d8079b'] — See what the last result commit contains
- run: ['git', 'show', '--stat', '99ef026'] — See the spec rewrite commit
- run: ['git', 'show', '--stat', 'cc3cf33'] — See the delivered change set
- run: ['git', 'show', '12bc32e', '--stat'] — See the earlier result commit contents
- run: ['git', 'show', '12bc32e', '--', 'docs/program/agent/20261208193411_make-an-engine-pause-hold-only-the-task-.qa.md'] — Read the QA report of the delivered change
- run: ['git', 'show', 'cc3cf33', '--', 'docs/engine-behaviour.md'] — Read the behaviour doc change
- run: ['git', 'show', 'cc3cf33', '--', 'docs/engine-behaviour-audit.md'] — Read the audit doc change
- bash: cd /Users/okalistratov/Documents/sites/metaharness && python3 -m unittest discover -s tests 2>&1 | tail -40 — Capture current full-suite result
- run: ['python3', '-m', 'unittest', 'discover', '-s', 'tests'] — Check current full-suite state against the four recorded failures
- recall — Recall earlier baseline failure list instead of re-running the noisy suite
- run: ['python3', '-c', "import subprocess;r=subprocess.run(['python3','-m','unittest','discover','-s','tests'],capture_output=True,text=True);lines=[l for l in r.stderr.splitlines() if l.startswith(('FAIL:','ERROR:'))];print('exit',r.returncode);print(chr(10).join(lines))"] — Get the exact failure/error list without the noisy test output
- run: ['git', 'show', 'cc3cf33', '--', 'CHANGELOG.md'] — Check the changelog note added with the change
- run: ['python3', '-m', 'unittest', 'tests.test_coding_agent.CodingAgentTest.test_a_progress_checkpoint_without_an_answer_fails_the_attempt'] — Check whether the fourth recorded failure still fails
- run: ['git', 'log', '--oneline', '-8', 'cc3cf33'] — Determine whether the fourth failure was fixed before the change
- run: ['git', 'merge-base', '--is-ancestor', '0b27ed9', 'HEAD'] — Check whether the decision-ending fix is already in history
- run: ['git', 'log', '--oneline', '-3', '0b27ed9'] — See where the fix commit sits
- run: ['git', 'show', '99ef026', '--', 'docs/program/specs/20261208193411_make-an-engine-pause-hold-only-the-task-.md'] — See exactly what the rewritten specification changed
- run: ['python3', '-m', 'unittest', 'tests.test_tasks.TasksTest.test_a_pause_holds_only_its_own_task', 'tests.test_tasks.TasksTest.test_a_paused_task_stays_listed_while_other_work_is_reported', 'tests.test_tasks.TasksTest.test_the_automatic_retry_schedule_never_lifts_a_pause', 'tests.test_tasks.TasksTest.test_a_paused_source_waits_for_its_handover_acceptance', 'tests.test_tasks.TasksTest.test_an_acceptance_leaves_a_resumed_or_cancelled_source_alone', 'tests.test_tasks.TasksTest.test_an_accepted_handover_resumes_its_paused_source', 'tests.test_tasks.TasksTest.test_rework_and_restart_lift_a_pause', 'tests.test_tasks.TasksTest.test_a_paused_task_resumes_explicitly_at_its_stage', 'tests.test_tasks.TasksTest.test_a_paused_task_is_not_runnable_and_is_reported', 'tests.test_daemon.DaemonTest.test_a_pause_holds_only_its_own_task', 'tests.test_daemon.DaemonTest.test_a_paused_task_is_reported_when_nothing_else_is_runnable', 'tests.test_daemon.DaemonTest.test_an_accepted_handover_returns_its_paused_source'] — Verify the task's pause checks pass
- search_files: holds|hold the|starts no other|advance past|queue back @ tests — Look for stale checks asserting a paused task blocks its project
- search_files: paus @ docs/engine-behaviour.md — Review all pause passages in the behaviour description
- search_files: paus @ docs/engine-behaviour-audit.md — Review all pause passages in the delivery audit
- run: ['git', 'diff', '--stat', 'ec23a05', 'HEAD', '--', 'src'] — Confirm product code is unchanged since the pre-change baseline
- read_file: tests/test_release_train.py — Confirm the release-level paused-task test is unchanged release handling
- run: ['ls', 'docs/program/agent'] — Find the current task's agent artifacts
- read_file: docs/program/agent/20261208193411_make-an-engine-pause-hold-only-the-task-.md — Read the previous attempt's agent report
- run: ['python3', '-m', 'unittest', 'tests.test_coding_agent'] — Check whether the fourth recorded failure is order-dependent or already fixed
- run: ['git', 'log', '--oneline', '-3', '--', 'tests/test_coding_agent.py'] — See when the coding-agent checkpoint test last changed
- run: ['git', 'merge-base', '--is-ancestor', '95f8e80', 'HEAD'] — Check whether the test-harness change is already in history
- run: ['git', 'show', '95f8e80', '--stat'] — See what that commit changed
- run: ['git', 'merge-base', '--is-ancestor', '95f8e80', 'ec23a05'] — Determine whether the harness change predates this task's baseline
- run: ['git', 'show', '95f8e80', '--', 'tests/test_coding_agent.py'] — See how the coding-agent test changed
- run: ['git', 'log', '--oneline', 'ec23a05..HEAD', '--', 'src'] — Check whether product code changed in this task's range
- run: ['git', 'log', '--oneline', '-3', '--', 'src/forgel/release_train.py'] — Find when the queue-selection behaviour last changed
- search_files: def eligible_pending_task|def next_pending_task|def resume_handed_over|def pause_task|def listed_tasks @ src/forgel — Locate the pause-related engine functions
- read_file: src/forgel/release_train.py — Confirm the queue skips a paused task instead of blocking the project
- read_file: src/forgel/tasks.py — Confirm handover acceptance resumes only a source still paused
- read_file: src/forgel/tasks.py — Confirm next pending task skips a paused task and the listed tasks include it
- search_files: def project_state @ src/forgel — Check the project state reports the paused task as paused
- read_file: src/forgel/daemon.py — Confirm project state names a paused task as paused without claiming a project block
- run: ['python3', '-m', 'unittest', 'tests.test_tasks'] — Confirm the whole task module is green
- read_file: tests/test_tasks.py — Review the pause checks against the rewritten acceptance criteria
- read_file: docs/engine-behaviour.md — Read the task state list and blocking passages to align the pause entry
- read_file: docs/engine-behaviour.md — Read the acceptance checklist lines for pause
- edit_file: docs/engine-behaviour.md — State the handover-acceptance lift in the pause state entry so the description carries one pause semantics
- read_file: docs/engine-behaviour.md — Check the resume/retry acceptance item for the same consistency
- run: ['python3', '-c', "p='docs/engine-behaviour.md'\nfor i,l in enumerate(open(p,encoding='utf-8'),1):\n    n=len(l.rstrip('\\n'))\n    if n>79: print(i,n)"] — Check documentation line width convention
- search_files: 79|line length @ Makefile — Check for a line-length rule that applies to docs
- search_files: engine-behaviour @ tests — Confirm no test reads the behaviour document
- search_files: paus @ CHANGELOG.md — Check the changelog pause statements stay consistent
- run: ['git', 'diff', '--', 'docs/engine-behaviour.md'] — Review the documentation edit
- run: ['python3', '-m', 'unittest', 'tests.test_tasks.TasksTest.test_a_pause_holds_only_its_own_task', 'tests.test_tasks.TasksTest.test_a_paused_task_stays_listed_while_other_work_is_reported', 'tests.test_tasks.TasksTest.test_the_automatic_retry_schedule_never_lifts_a_pause', 'tests.test_tasks.TasksTest.test_a_paused_source_waits_for_its_handover_acceptance', 'tests.test_tasks.TasksTest.test_an_acceptance_leaves_a_resumed_or_cancelled_source_alone', 'tests.test_tasks.TasksTest.test_an_accepted_handover_resumes_its_paused_source', 'tests.test_tasks.TasksTest.test_rework_and_restart_lift_a_pause', 'tests.test_tasks.TasksTest.test_a_paused_task_resumes_explicitly_at_its_stage', 'tests.test_tasks.TasksTest.test_a_paused_task_is_not_runnable_and_is_reported', 'tests.test_daemon.DaemonTest.test_a_pause_holds_only_its_own_task', 'tests.test_daemon.DaemonTest.test_a_paused_task_is_reported_when_nothing_else_is_runnable', 'tests.test_daemon.DaemonTest.test_an_accepted_handover_returns_its_paused_source'] — Re-run the task's own pause checks after the documentation edit
- read_file: tests/test_tasks.py — Review the remaining pause checks (recorded stage, untouched sources)
- search_files: def test_a_paused_task_resumes_explicitly_at_its_stage|def test_a_paused_task_is_not_runnable_and_is_reported @ tests/test_tasks.py — Review the stage-recording and reporting checks
- read_file: tests/test_tasks.py — Read the recorded-stage resume check
- read_file: tests/test_tasks.py — Read the unstarted/reported pause check
- run: ['python3', '-m', 'unittest', 'tests.test_tasks.TasksTest.test_a_pause_holds_only_its_own_task', 'tests.test_tasks.TasksTest.test_a_paused_task_stays_listed_while_other_work_is_reported', 'tests.test_tasks.TasksTest.test_the_automatic_retry_schedule_never_lifts_a_pause', 'tests.test_tasks.TasksTest.test_a_paused_source_waits_for_its_handover_acceptance', 'tests.test_tasks.TasksTest.test_an_acceptance_leaves_a_resumed_or_cancelled_source_alone', 'tests.test_tasks.TasksTest.test_an_accepted_handover_resumes_its_paused_source', 'tests.test_tasks.TasksTest.test_rework_and_restart_lift_a_pause', 'tests.test_tasks.TasksTest.test_a_paused_task_resumes_explicitly_at_its_stage', 'tests.test_tasks.TasksTest.test_a_paused_task_is_not_runnable_and_is_reported', 'tests.test_daemon.DaemonTest.test_a_pause_holds_only_its_own_task', 'tests.test_daemon.DaemonTest.test_a_paused_task_is_reported_when_nothing_else_is_runnable', 'tests.test_daemon.DaemonTest.test_an_accepted_handover_returns_its_paused_source'] — Final run of the task's own checks
