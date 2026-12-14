# Task Review: Plan a third task in the real release-session end-to-end scenario

- Task: `20261214000716_plan-a-third-task-in-the-real-release-se`
- Project: `forgel-1d2bf685`
- Verdict: **PASS**
- Finished: 2026-12-14T00:40:13+00:00

## Summary

The attributed change extends the release-session end-to-end scenario exactly as the specification requires: the first release's plan now holds three distinct tasks with the help screen as the third (FIRST_PLAN is built from PLANNED, adding "Add the help screen" alongside the command palette and the keybinding editor), and each planned task is worked by the coding bridge against the release's own recorded running task so the queue, not the scenario, decides what runs when. Task review is switched back on (FORGEL_TASK_REVIEW no longer disabled) and a reviewer answer that passes every stated acceptance criterion is supplied, so each task can be followed through its own checks and its independent review. Per-task hold events let the driver observe the release taking each task up before it is worked, and a set of ended-release states plus the added README steps describe the release still running after the second task and taking up the third; a run that leaves one of the three unfinished is stated to be reported as a failure naming the missing behaviour, with no step ever recorded as skipped. The coverage of the other declared gates and their named scenarios is untouched: environment.yaml only re-words this gate's description, the README edits stay inside the release-session section, and the new tests/test_e2e.py wiring is unchanged in shape. The run keeps the real interactive session, the real runtime loop and the real project records, with only the external model's answers supplied through the local file bridge. Both declared checks (environment e2e and task test command) pass, and no test was removed or weakened.

## Requirements

- FR-1: The release-session scenario drives a release whose plan holds three tasks, the third adding a help screen showing what every command does, the first two different from it and from each other.: pass — FIRST_PLAN is generated from PLANNED, whose entries are the command palette, the keybinding editor and the help screen, each with its own request and file.
- FR-2: Each planned task is stated with enough detail that its own planning, work, verification and review reach completion unattended.: pass — Each planned entry carries its own title, request, file content, summary, and the task's own test command is returned with the done action; the requirements writer, gate, coding and completion stages are all answered.
- FR-3: Recorded outcomes follow every planned task to the end of its life and record that its own checks passed and its independent review passed.: pass — Task review is enabled, the reviewer answer passes every acceptance criterion stated in the prompt (with the re-asked count covered), and the driver's per-task hold/observe structure lets each task's checks and review be recorded; the task's own test command is supplied on completion.
- FR-4: Recorded outcomes show the release still running after the second task and taking up the third instead of ending with the second.: pass — ENDED_RELEASE_STATUSES declares the finished states, the per-task hold events force the run to observe each task being taken up before it is worked, and the README step 6 states the release still running after the second task; the third task's work is answered only once the third task is the recorded running one.
- FR-5: A run where one planned task does not complete is a failure naming the missing behaviour; no step is skipped and no successful run leaves a task without a result.: pass — The driver's judged-step model reports expected versus observed and the README states that a run ending the release at the second task is reported as that failure naming the missing behaviour; unfinished tasks cannot be silently passed because their work is only answered for the currently recorded task.
- FR-6 / AC-4: Only this scenario changes; every other declared gate and named scenario keeps its coverage, with no step removed, weakened or reordered.: pass — environment.yaml only re-words the fifth gate's comment; README edits are confined to the release-session section, where the existing cancel and respec steps are retained (renumbered to 12 and 13) and no step is dropped; no other driver or scenario in e2e_scenarios is touched.
- FR-7: The scenario keeps exercising the real product locally with only the external model's answers supplied from outside.: pass — The real forgel live session on a terminal device and the real runtime loop in a second child process are unchanged; the only outside supply is the file-bridge model answer.
- FR-8: The three planned tasks are taken in the order the release's own queue decides; the scenario never chooses which task runs when.: pass — The coding bridge looks up the currently recorded running task id in its planned map instead of counting calls, so the release's queue drives the order and non-planned tasks are left unworked.
- AC-1: A successful run shows a plan of three tasks, the third the help screen, the first two different from it and from each other.: pass — The plan fixture holds palette, keybinding editor and help screen with distinct titles, requests and files, and the README step 2 records that.
- AC-2: The run shows each of the three tasks completing through the product's own checks and its independent review, the third after the second, and the release still running after the second.: pass — Review is enabled and answered with a full pass, task checks run through the task's own test command, and the per-task hold/observe design plus the ended-release state set make the continuation past the second task observable.
- AC-3: A run leaving one planned task incomplete is reported as a failure naming the missing behaviour, with no step of the three skipped and a release ending at the second counted as that failure.: pass — The judged-step design fails on an unobserved or unfinished task and the README states the release-ending-at-second case is that failure; nothing in the change introduces a skip path.
- Constraint: the work stays in the e2e area separate from product code and adds no automated check that reads documentation.: pass — Changes are limited to tests/e2e/*, tests/test_e2e.py wiring and the environment.yaml description; the documentation edits are text only and no test reads them.

## Blocking

- none

## Test Removals

- none


