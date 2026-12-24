# Agent Run: Make the declared real-terminal client e2e complete and pass for every declared scenario

- Task: `20261224163420_make-the-declared-real-terminal-client-e`
- Status: `done`
- Repository: `main`
- Steps: 104
- Finished: 2026-12-24T17:42:10+00:00

## Requirements

- see the task specification below

## Acceptance Criteria

- see the task specification below

## Constraints

- see the task specification below

## Assumptions

- The full declared real-terminal run was executed directly against the sibling client repository installed by the gate; it passed all 46 scenarios and the new cleanup/progress checks.
- The new wait limits (setup, git fixture setup, scroll and process cleanup) were chosen within the gate's existing duration budget and stated as constants in the gate.

## Test Removals

- none

## Context

- Window limit: 1000000 tokens (usable 800000)
- Sessions: 1
- Handoffs: 0
- Model calls: 104
- Estimated input tokens (all calls): 25464394
- Provider input/output tokens: 29694168 / 88177
- Provider cache hit/miss tokens: 29285760 / 408408
- Estimated prompt at the end: 412244 tokens
- State: not needed

## Specification (`docs/program/specs/20261224163420_make-the-declared-real-terminal-client-e.md`)

# Task Spec: Make the declared real-terminal client e2e complete and pass for every declared scenario

## Document Information

| Field | Value |
|-------|-------|
| Feature | Make the declared real-terminal client e2e complete and pass for every declared scenario |
| Project | — |
| Task | `20261224163420_make-the-declared-real-terminal-client-e` |
| Plan | `` |
| Repository | `main` |
| Status | Specification |
| Version | 1.0.0 |
| Created | 2026-12-24T17:04:58+00:00 |
| Source | Plan `` |
| Author | Forgel requirements writer |

## Research

—

## Overview

The declared real-terminal end-to-end run of the delivered Forgel Code client against the running engine does not finish. The run stalls on a declared scenario (the pending-question list), so later declared scenarios — task acceptance and sending a task back — never run, and the gate ends without a deterministic outcome for each declared scenario. The owner therefore gets no evidence that the delivered client's terminal behaviour works, and a stalled run can be stopped for lack of progress rather than failing on a checked behaviour.

**Outcome:** The declared real-terminal end-to-end run completes the whole declared scenario set in a single invocation, reports success only when every declared scenario passes, and reports a pass for the pending-question list, task acceptance and sending a task back. Every wait is bounded, so no scenario blocks on the terminal, the display, the engine or a running process, and no later declared scenario is left unrun. The pending-question list is shown on the live terminal screen with every pending question, its prompt and its options; the owner's interaction finishes and each answer is recorded against its question and delivered to the asking agent. Task acceptance and sending a task back then run in the same declared run and report the engine's outcomes, matching the engine's own task records. A regression in any declared scenario still fails the run deterministically, naming the broken behaviour, never as a hang, a skip or a pass.

## Product Intent

Forgel Code is Forgel's real interactive terminal client, and real-terminal end-to-end verification is mandatory: it exercises the real client on a real interactive terminal and must fail on a regression, not on stubs or simulated input (D-019, D-020, D-051, D-071). The agent question surface — several pending questions shown as one list of options with the owner's free text, including a multi-select variant — and the owner's decisions to accept a finished task or send it back with a reason are part of the delivered client experience (D-044, D-045, D-046, D-083). A gate whose declared scenarios do not complete gives no evidence for any of this and cannot serve as the proof of the client's terminal behaviour.

## User Experience

The owner runs the declared real-terminal end-to-end gate and sees every declared scenario start and finish with its own clear outcome. In it, several pending agent questions appear together on the live terminal screen as one ordered list, showing each question, its options and how the interaction progresses; the owner answers them one after another and the session returns to its normal input. In the same run the owner accepts a finished task and sends another finished task back with a stated reason from the installed terminal client, and sees the engine's own result for each. When a behaviour is broken, the gate fails and names the behaviour that broke instead of hanging or silently stopping, and every declared scenario still reports its own outcome.

## Roadmap

—

## Goals

- Make the declared real-terminal agent-client end-to-end run complete every declared scenario in one run and pass.
- Make every wait in the run bounded so no scenario blocks on the terminal, the display or the engine and no later declared scenario is left unrun.
- Prove the pending-question list, task acceptance and task send-back on the live terminal in that same run, with the engine's own records as evidence.
- Keep a regression in any declared scenario a deterministic, named failure rather than a hang, a skip or a pass.

## Non-Goals

- Redesigning or extending the client's terminal interface beyond making the declared scenarios show their behaviour and pass.
- Adding new declared scenarios, or re-adding the deliberately removed no-project scenarios.
- Removing or redefining a declared scenario to make the run pass; the declared set stays and its behaviour is made verifiable and passing.
- Changing the engine's documented daemon API contract, the release process, the planning process or the roadmap.
- Any automated check that reads documentation text; documentation stays verified by review.

## User Decisions

| ID | Decision | Source |
|----|----------|--------|
| — | Verification must be a full end-to-end run in a real terminal covering the main usage scenarios; verification on stubs or simulated input does not count (D-019, D-020). | Owner messages of 2026-12-02 recorded as D-019 and D-020 in the project decisions. |
| — | A universal agent question mechanism: several pending questions shown as one ordered list of options plus a free-text answer, rendered like Claude Code, with a separate multi-select variant (D-044, D-045, D-046). | Owner message, item 3 of the Forgel Code remarks; recorded as D-044, D-045 and D-046. |
| — | Real-terminal end-to-end verification remains mandatory and must fail on a regression (D-051, D-071). | Recorded as D-051 and D-071 in the project decisions. |
| — | Every declared end-to-end scenario has a deterministic, reliably verifiable outcome, and state is fully reset between scenarios or groups with a reset cost proportionate to the goal (D-122, D-142). | Owner message introducing the binding end-to-end rules; recorded as D-122 and D-142. |
| — | Automated tests that read documentation files are forbidden; documentation correctness is established by review of the text (D-123, D-143). | Owner messages on the rule prohibiting documentation tests; recorded as D-123 and D-143. |
| — | Any test at any stage runs through one internal wrapper that emits structured real-time progress suitable for the watchdog, with the adapter-first rule and no accumulated buffering (D-144, D-145). | Owner replan request on the test environment; recorded as D-144 and D-145. |
| — | In Forgel Code, pressing Enter must send the typed message, including after a task list command whose result is empty (D-073, D-082, D-083). | Owner messages on the Enter defect and the empty task list; recorded as D-073, D-082 and D-083. |

## Functional Requirements

- **FR-1**: The declared real-terminal end-to-end run of the delivered client against the running engine exercises the entire declared scenario set in a single invocation and reports success only when every declared scenario reports a pass; the pending-question list, task acceptance and sending a task back are declared scenarios of that same run and report their outcomes there.
- **FR-2**: The run always reaches the end of the declared set: a scenario that fails is reported with its own failed outcome, and every remaining declared scenario still runs and reports its own outcome in the same run, so no later declared scenario is left unrun.
- **FR-3**: The run reports each declared scenario's start and its finished outcome as it happens while the run proceeds, and it ends only through reported outcomes of checked behaviour, never because it made no progress.
- **FR-4**: Every wait of the run for a screen, a terminal action, an engine state, a display or a running process is bounded by a stated limit; when the awaited thing does not appear within its limit, the run records a failed check naming the behaviour that did not appear together with what it observed, and proceeds.
- **FR-5**: No declared scenario can hold the run without a reported outcome, and everything a scenario opened — its terminal session, its display and the processes it started — is ended before the next scenario begins, whether that scenario passed or failed.
- **FR-6**: The whole declared set finishes within the run's declared duration budget, and the state reset between scenarios stays within its declared share of that budget.
- **FR-7**: When several agent questions are pending for the session's project at once, the live terminal screen presents them together as one ordered list showing each pending question's prompt and every option's label and description, states which question is being answered and how many remain after it, and takes the owner's answer for each in turn until the interaction finishes and the session returns to its normal input.
- **FR-8**: The engine hands every pending question of the session's project to the connected live client with its prompt, its ordered options carrying label and description and whether more than one option may be chosen; each owner answer is recorded against the question it answers and, for questions asked together, is delivered to the asking agent only once every question of the group is settled and is never applied to another question.
- **FR-9**: In the same declared run the owner accepts a finished task and sends another finished task back with a stated reason from the installed terminal client; each terminal reports the engine's own outcome, the request is never answered as one the engine does not know, and afterwards the engine's task records show the accepted task finished exactly as it was with the owner's confirmation recorded, and the sent-back task waiting for implementation again with the stated reason readable.
- **FR-10**: Every declared scenario gives the same outcome when run alone, inside the full declared set and in another order, because the prepared project and client state is fully restored between scenarios.
- **FR-11**: A regression in any declared real-terminal scenario fails the run deterministically and names the broken behaviour with the evidence observed, never as a hang, a skipped scenario or a pass; a behaviour that cannot be observed reliably is changed to a verifiable criterion or its scenario is removed from the declared set with recorded justification.

## User Stories

- As the owner I want the declared real-terminal client gate to run every declared scenario in one run and report a clear outcome for each, so that I can trust the delivered client's terminal behaviour.
- As the owner I want several pending agent questions shown together on the live terminal screen with their options and my answers recorded against the right question, so that I can decide while the agent waits.
- As the owner I want to accept a finished task and send another one back with a stated reason from the terminal client and see the engine's own outcome, so that I can steer the work without leaving the terminal.
- As a reviewer I want a regression in any declared real-terminal scenario to fail the gate deterministically and name the broken behaviour, so that a broken client is never mistaken for a hang or a pass.

## Acceptance Criteria

- **AC-1**: One invocation of the declared real-terminal end-to-end run reports success only when every declared scenario reports a pass, and the reported set includes the pending-question list, task acceptance and sending a task back.
- **AC-2**: In a run where one declared scenario fails, that scenario is reported as failed with the observed evidence, and every other declared scenario still runs and reports its own outcome in the same run.
- **AC-3**: Each declared scenario's start and finished outcome are reported while the run is still going, and the run concludes with an outcome for every declared scenario it started.
- **AC-4**: When an expected screen, terminal response or engine state never appears, the affected check fails within its stated limit, names the missing behaviour together with the observed screen or state, and the run continues with the next declared scenario.
- **AC-5**: The whole declared set finishes within the run's declared duration budget, the reset between scenarios stays within its declared share, and no terminal, display or engine process started by the run remains afterwards.
- **AC-6**: With several questions pending at once, the live terminal screen shows every pending question's prompt and every option's label and description, states the position of the question being answered and how many remain, and after the owner answers each question the session returns to its normal input.
- **AC-7**: Each answer is recorded against its own question only, and the asking agent receives the group's answers together only after the last question of the group is settled.
- **AC-8**: The task acceptance and task send-back scenarios in the same declared run report the engine's outcome for a finished task and never a refusal as an unknown request; the engine's records afterwards show the accepted task finished unchanged with the confirmation recorded, and the sent-back task waiting for implementation again with the stated reason.
- **AC-9**: The pending-question list, task acceptance and task send-back scenarios each pass when run alone, inside the full declared set and in another order, each starting from fully reset state.
- **AC-10**: When a declared behaviour is absent, the run is red with a failed check naming that behaviour and the evidence it observed; no declared scenario is reported skipped or passed when its behaviour could not be observed.
- **AC-11**: The declared scenario list, the scenarios the run executes and the project's declared end-to-end scenario list stay the same set in the same order, and each declared scenario is an executable step of the run.

## Work Packages

### 1. The whole declared real-terminal scenario set completes in one run
- The declared real-terminal end-to-end run of the delivered client against the running engine exercises the entire declared scenario set in a single invocation and reports success only when every declared scenario reports a pass; the pending-question list, task acceptance and sending a task back are declared scenarios of that same run and report their outcomes there.
- The run always reaches the end of the declared set: a scenario that fails is reported with its own failed outcome, and every remaining declared scenario still runs and reports its own outcome in the same run, so no later declared scenario is left unrun.
- The run reports each declared scenario's start and its finished outcome as it happens while the run proceeds, and it ends only through reported outcomes of checked behaviour, never because it made no progress.
- One invocation of the declared real-terminal end-to-end run reports success only when every declared scenario reports a pass, and the reported set includes the pending-question list, task acceptance and sending a task back.
- In a run where one declared scenario fails, that scenario is reported as failed with the observed evidence, and every other declared scenario still runs and reports its own outcome in the same run.
- Each declared scenario's start and finished outcome are reported while the run is still going, and the run concludes with an outcome for every declared scenario it started.

### 2. Bounded waiting and clean state between scenarios
- Every wait of the run for a screen, a terminal action, an engine state, a display or a running process is bounded by a stated limit; when the awaited thing does not appear within its limit, the run records a failed check naming the behaviour that did not appear together with what it observed, and proceeds.
- No declared scenario can hold the run without a reported outcome, and everything a scenario opened — its terminal session, its display and the processes it started — is ended before the next scenario begins, whether that scenario passed or failed.
- The whole declared set finishes within the run's declared duration budget, and the state reset between scenarios stays within its declared share of that budget.
- When an expected screen, terminal response or engine state never appears, the affected check fails within its stated limit, names the missing behaviour together with the observed screen or state, and the run continues with the next declared scenario.
- The whole declared set finishes within the run's declared duration budget, the reset between scenarios stays within its declared share, and no terminal, display or engine process started by the run remains afterwards.

### 3. Pending questions shown on the live terminal and answered
- When several agent questions are pending for the session's project at once, the live terminal screen presents them together as one ordered list showing each pending question's prompt and every option's label and description, states which question is being answered and how many remain after it, and takes the owner's answer for each in turn until the interaction finishes and the session returns to its normal input.
- The engine hands every pending question of the session's project to the connected live client with its prompt, its ordered options carrying label and description and whether more than one option may be chosen; each owner answer is recorded against the question it answers and, for questions asked together, is delivered to the asking agent only once every question of the group is settled and is never applied to another question.
- With several questions pending at once, the live terminal screen shows every pending question's prompt and every option's label and description, states the position of the question being answered and how many remain, and after the owner answers each question the session returns to its normal input.
- Each answer is recorded against its own question only, and the asking agent receives the group's answers together only after the last question of the group is settled.

### 4. Task acceptance and sending a task back in the same declared run
- In the same declared run the owner accepts a finished task and sends another finished task back with a stated reason from the installed terminal client; each terminal reports the engine's own outcome, the request is never answered as one the engine does not know, and afterwards the engine's task records show the accepted task finished exactly as it was with the owner's confirmation recorded, and the sent-back task waiting for implementation again with the stated reason readable.
- The task acceptance and task send-back scenarios in the same declared run report the engine's outcome for a finished task and never a refusal as an unknown request; the engine's records afterwards show the accepted task finished unchanged with the confirmation recorded, and the sent-back task waiting for implementation again with the stated reason.

### 5. Deterministic failure, order independence and a consistent declared set
- Every declared scenario gives the same outcome when run alone, inside the full declared set and in another order, because the prepared project and client state is fully restored between scenarios.
- A regression in any declared real-terminal scenario fails the run deterministically and names the broken behaviour with the evidence observed, never as a hang, a skipped scenario or a pass; a behaviour that cannot be observed reliably is changed to a verifiable criterion or its scenario is removed from the declared set with recorded justification.
- The pending-question list, task acceptance and task send-back scenarios each pass when run alone, inside the full declared set and in another order, each starting from fully reset state.
- When a declared behaviour is absent, the run is red with a failed check naming that behaviour and the evidence it observed; no declared scenario is reported skipped or passed when its behaviour could not be observed.
- The declared scenario list, the scenarios the run executes and the project's declared end-to-end scenario list stay the same set in the same order, and each declared scenario is an executable step of the run.

## End-to-end Scope

—

## Scope Boundaries

- The declared real-terminal end-to-end run of the delivered client against the running engine: completion of the whole declared scenario set in one run, per-scenario outcomes and scenario progress.
- Bounded waiting throughout that run so no scenario can block on the terminal, the display, the engine or a running process, and no later declared scenario is left unrun.
- The pending-question list scenario: several pending questions shown as one ordered list with prompts and options on the live terminal screen, the owner's interaction finished, answers attributed to their questions and delivered to the asking agent.
- The engine's hand-off of pending questions to a connected live client with their prompts, ordered options carrying label and description and whether more than one option may be chosen, and the recording and delivery of the answers.
- Task acceptance and task send-back scenarios running in the same declared run and reporting the engine's outcomes against the engine's task records.
- State reset between declared scenarios, order independence of each declared scenario, and keeping the declared scenario set consistent with what the run can execute and with the project's declared end-to-end scenario list.
- Redesigning or extending the client's terminal interface beyond making the declared scenarios show their behaviour and pass.
- Adding new declared scenarios, or re-adding the deliberately removed no-project scenarios.
- Removing or redefining a declared scenario to make the run pass; the declared set stays and its behaviour is made verifiable and passing.
- Changing the engine's documented daemon API contract, the release process, the planning process or the roadmap.
- Any automated check that reads documentation text; documentation stays verified by review.

## Risks

- The pending-question list rendering lives in the client repository; if the missing behaviour is on that side, this repository alone cannot make the scenario pass, and the gap must be reported rather than hidden by weakening the check.
- The real-terminal run is long; bounding every wait and keeping the reset proportionate must both hold, or the run fails its own duration budget even when every behaviour works.
- Making waits bounded introduces a timing trade-off: limits too short make the gate flaky on a loaded machine and break determinism, limits too long let a broken scenario consume the budget, so limits must be long enough for the external answers and finite for a missing outcome.
- A dead or unresponsive display connection can still block an interactive call; a dead display must end a scenario with a named failure and clean up its processes.
- Loosening a check — accepting partial option text, fewer pending questions, or a reported outcome that does not match the engine's record — would make the gate green without proving the behaviour; this is forbidden.
- Changing the prepared fixture or the state reset to make the question list pass could break the order independence of the declared scenarios; the reset must stay complete and cheap.
- Terminal sessions, displays and child processes accumulate across many scenarios; a leak in one scenario turns later scenarios red or leaves a later scenario unrun.
- A long watched run can be stopped as hung; the run's scenario progress must be reported as it happens so a healthy long run is not mistaken for a stuck one.
- Documentation about this behaviour cannot be guarded by automated checks (D-123, D-143), so an inaccurate description is caught only by review.

## Open Questions

- None.

## Assumptions

- The whole declared real-terminal run is the affected end-to-end unit: the change is the completeness and pass of the whole declared set in one run, so the whole unit is declared rather than individual scenarios.
- The client is delivered by its own repository, is installed and driven by the run itself, and is not changed by this task; where the pending-question list does not yet show the pending questions with their options and finish the owner's interaction, the engine's hand-off of pending questions and the recording of their answers is the part this repository owns.
- The engine already exposes pending questions with their options and answer recording through its own question mechanism and its documented client operations, and the run drives the delivered client against the running engine through them.
- The run's declared duration budget and reset share remain the gate's own stated limits; a scenario whose awaited outcome never appears fails within its own limit instead of consuming the whole budget.
- The external model service's answers and the real display with its terminal emulator are already available in the environment that runs the declared gate; a missing capability is reported as a failure, never as a pass.
- No owner product decision is needed: the intent states the expected behaviour — complete every declared scenario in one run and pass, no blocking, regressions still fail naming the broken behaviour — and the recorded decisions fix the question surface, the mandatory real-terminal verification and the deterministic, fully reset scenario rules.

## Related Documents

- tests/e2e/README.md
- environment.yaml
- docs/daemon-api.md
- FORGEL.md
- AGENTS.md

## Revision History

- 1.0.0 — 2026-12-24 — Initial specification for the declared real-terminal client end-to-end completion task.
- 1.2.0 — 2026-12-24 — Requirements and acceptance kept as lists and grouped into five titled cohesive work packages of at most four acceptance criteria each; implementation details removed from requirements, acceptance, constraints, goals, user stories, risks, assumptions and open questions.


## Summary

Hardened the declared real-terminal client e2e gate so it completes the whole declared scenario set with a reported outcome for every scenario and clean state between scenarios. Each scenario now runs inside an isolated try/finally: start and finish progress are always reported, a failed reset, scenario exception, cleanup failure or engine-worker failure is recorded as a failed check with evidence and never stops later scenarios; the gate also adds explicit progress-coverage, duration/reset-budget and post-run process-cleanup checks. Every previously ignored or repeated wait now fails with a named check and observed screen within a stated limit (including bounded history loops, question waits/answers, resize work waits, interrupts, session startup and scrolling), and setup subprocesses are bounded. The terminal driver (tests/e2e/terminal_driver.py) now starts Xvfb and xterm in their own sessions, detects a dead display or terminal as a named GateError instead of crashing or blocking, and tears down the terminal process tree and pipes before the next scenario. The pending-question list check now requires both the question position and the remaining count, question scenarios stop cleanly after a bounded missed screen, and the README documents the gate's per-scenario outcomes, bounded waits and cleanup. The engine question hand-off already supplied every pending question with prompt, ordered label/description options and multi_select and recorded grouped deliveries; regression coverage was added for several pending questions reported together and delivered only after the last settles. Verified with the full declared real-terminal run (46/46 scenarios passed in 744.4s, progress 46/46, cleanup green), reordered subset runs, a temporary failure-injection check that later scenarios still ran, and the unit tests below.

## Files Changed

This task's own work only; work another task recorded is not part of it.

- `tests/e2e/README.md`
- `tests/e2e/run_client_terminal_e2e.py`
- `tests/e2e/terminal_driver.py`
- `tests/test_client_terminal_gate.py`
- `tests/test_questions.py`

## Commands

- `["ls", "-la", "tests/e2e"]` → exit 0
- `["wc", "-l", "tests/e2e/run_client_terminal_e2e.py"]` → exit 2
- `["grep", "-rn", "HANDLED_OPERATIONS\\|\"answer\"", "src/forgel"]` → exit 0
- `["grep", "-rln", "LIST_QUESTIONS\\|question_list\\|pending_questions\\|api_questions", "tests"]` → exit 0
- `["python3", "-c", "import os; print(os.environ.get('FORGEL_REPO_CODE','')); print(os.path.exists('/code'))"]` → exit 0
- `["which", "Xvfb", "xterm"]` → exit 0
- `["env", "FORGEL_E2E_SCENARIOS=question_list", "PYTHONPATH=src", "python3", "tests/e2e/run_client_terminal_e2e.py"]` → exit 0
- `["env", "FORGEL_E2E_SCENARIOS=question_list,task_accept,task_send_back", "PYTHONPATH=src", "python3", "tests/e2e/run_client_terminal_e2e.py"]` → exit 0
- `["env", "PYTHONPATH=src", "python3", "tests/e2e/run_client_terminal_e2e.py"]` → exit 0
- `["ls", "-la", "docs/program/agent/20261224163420_make-the-declared-real-terminal-client-e.transcript.jsonl"]` → exit 0
- `["wc", "-l", "tests/e2e/run_client_terminal_e2e.py", "tests/e2e/terminal_driver.py", "src/forgel/api_questions.py", "src/forgel/questions.py"]` → exit 2
- `["python3", "-m", "unittest", "tests.test_client_terminal_gate", "tests.test_client_terminal_decisions", "tests.test_client_terminal_behaviours", "tests.test_daemon_questions_interrupt", "tests.test_questions"]` → exit 0
- `["ls", "-lT", "src/forgel/questions.py", "src/forgel/live.py", "src/forgel/api_questions.py", "tests/e2e/terminal_driver.py", "tests/test_client_terminal_gate.py", "tests/test_questions.py", "docs/program/specs/20261224163420_make-the-declared-real-terminal-client-e.md"]` → exit 0
- `["ls", "-lt", "tests", "src/forgel"]` → exit 0
- `["grep", "-rn", "run_client_terminal_e2e", "tests/test_e2e.py", "tests/test_test_progress.py", "tests/test_client_terminal_verify.py", "tests/test_client_terminal_project_modes.py", "tests/test_client_terminal_identity.py", "tests/test_client_terminal_resume.py", "tests/test_client_terminal_work_state.py"]` → exit 0
- `["grep", "-rln", "pending-question\\|question list\\|real-terminal", "docs/program/specs"]` → exit 0
- `["find", "docs/program/specs", "-name", "20261224*", "-maxdepth", "1"]` → exit 0
- `["find", "docs/program/agent", "-name", "20261224*review.md", "-maxdepth", "1"]` → exit 0
- `["python3", "-m", "unittest", "tests._tmp_question_screen_debug"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_client_terminal_gate", "tests.test_questions"]` → exit 1
- `["python3", "-m", "unittest", "tests.test_client_terminal_gate", "tests.test_questions"]` → exit 0
- `["env", "FORGEL_E2E_SCENARIOS=question_list,task_accept,task_send_back", "PYTHONPATH=src", "python3", "tests/e2e/run_client_terminal_e2e.py"]` → exit 0
- `["env", "FORGEL_E2E_SCENARIOS=task_send_back,startup_identity,question_list,task_accept", "PYTHONPATH=src", "python3", "tests/e2e/run_client_terminal_e2e.py"]` → exit 0
- `["grep", "-n", "self\\.terminal\\|self\\.xvfb\\|self\\._x\\|self\\.window", "tests/e2e/terminal_driver.py"]` → exit 0
- `["python3", "-m", "unittest", "tests._tmp_failure_debug"]` → exit 0
- `["env", "PYTHONPATH=src", "python3", "tests/e2e/run_client_terminal_e2e.py"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_client_terminal_gate", "tests.test_client_terminal_behaviours", "tests.test_client_terminal_decisions", "tests.test_client_terminal_verify", "tests.test_client_terminal_project_modes", "tests.test_client_terminal_identity", "tests.test_client_terminal_resume", "tests.test_client_terminal_work_state", "tests.test_questions", "tests.test_daemon_questions_interrupt"]` → exit 0
- `["python3", "-m", "unittest", "tests._tmp_dead_display_debug"]` → exit 1
- `["python3", "-m", "unittest", "tests._tmp_dead_display_debug"]` → exit 0
- `["env", "FORGEL_E2E_SCENARIOS=task_send_back,session_exit,question_list,startup_identity,task_accept", "PYTHONPATH=src", "python3", "tests/e2e/run_client_terminal_e2e.py"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_client_terminal_gate", "tests.test_questions"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_client_terminal_gate", "tests.test_questions"]` → exit 0

## Final Test Output

```
running tests.test_client_terminal_gate.BridgeStateTest.test_reset_forgets_requests_and_restores_the_answers
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_gate.BridgeStateTest.test_reset_forgets_requests_and_restores_the_answers", "type": "test_start"}
passed tests.test_client_terminal_gate.BridgeStateTest.test_reset_forgets_requests_and_restores_the_answers (0.001s)
FORGEL_TEST_EVENT {"duration": 0.001315, "status": "passed", "test": "tests.test_client_terminal_gate.BridgeStateTest.test_reset_forgets_requests_and_restores_the_answers", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_gate.BridgeStateTest.test_the_new_messages_are_answered_deterministically", "type": "test_start"}
running tests.test_client_terminal_gate.BridgeStateTest.test_the_new_messages_are_answered_deterministically
passed tests.test_client_terminal_gate.BridgeStateTest.test_the_new_messages_are_answered_deterministically (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000161, "status": "passed", "test": "tests.test_client_terminal_gate.BridgeStateTest.test_the_new_messages_are_answered_deterministically", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_gate.DeadDisplayTest.test_a_dead_display_names_the_failure_and_what_it_observed", "type": "test_start"}
running tests.test_client_terminal_gate.DeadDisplayTest.test_a_dead_display_names_the_failure_and_what_it_observed
passed tests.test_client_terminal_gate.DeadDisplayTest.test_a_dead_display_names_the_failure_and_what_it_observed (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000101, "status": "passed", "test": "tests.test_client_terminal_gate.DeadDisplayTest.test_a_dead_display_names_the_failure_and_what_it_observed", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_gate.EmptyTaskListReadingTest.test_a_screen_with_tasks_is_not_read_as_empty", "type": "test_start"}
running tests.test_client_terminal_gate.EmptyTaskListReadingTest.test_a_screen_with_tasks_is_not_read_as_empty
passed tests.test_client_terminal_gate.EmptyTaskListReadingTest.test_a_screen_with_tasks_is_not_read_as_empty (0.000s)
running tests.test_client_terminal_gate.EmptyTaskListReadingTest.test_the_client_s_empty_task_list_panel_is_read
FORGEL_TEST_EVENT {"duration": 0.000296, "status": "passed", "test": "tests.test_client_terminal_gate.EmptyTaskListReadingTest.test_a_screen_with_tasks_is_not_read_as_empty", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_gate.EmptyTaskListReadingTest.test_the_client_s_empty_task_list_panel_is_read", "type": "test_start"}
passed tests.test_client_terminal_gate.EmptyTaskListReadingTest.test_the_client_s_empty_task_list_panel_is_read (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000315, "status": "passed", "test": "tests.test_client_terminal_gate.EmptyTaskListReadingTest.test_the_client_s_empty_task_list_panel_is_read", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_gate.EmptyTaskListReadingTest.test_the_engine_s_no_tasks_statement_is_read", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 7.5e-05, "status": "passed", "test": "tests.test_client_terminal_gate.EmptyTaskListReadingTest.test_the_engine_s_no_tasks_statement_is_read", "type": "test_finish"}
running tests.test_client_terminal_gate.EmptyTaskListReadingTest.test_the_engine_s_no_tasks_statement_is_read
passed tests.test_client_terminal_gate.EmptyTaskListReadingTest.test_the_engine_s_no_tasks_statement_is_read (0.000s)
running tests.test_client_terminal_gate.FixtureTest.test_the_empty_project_holds_no_task_and_has_a_repository
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_gate.FixtureTest.test_the_empty_project_holds_no_task_and_has_a_repository", "type": "test_start"}
passed tests.test_client_terminal_gate.FixtureTest.test_the_empty_project_holds_no_task_and_has_a_repository (0.245s)
FORGEL_TEST_EVENT {"duration": 0.244999, "status": "passed", "test": "tests.test_client_terminal_gate.FixtureTest.test_the_empty_project_holds_no_task_and_has_a_repository", "type": "test_finish"}
running tests.test_client_terminal_gate.FreeTextReadingTest.test_a_task_without_an_action_answer_is_read_as_a_refusal
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_gate.FreeTextReadingTest.test_a_task_without_an_action_answer_is_read_as_a_refusal", "type": "test_start"}
passed tests.test_client_terminal_gate.FreeTextReadingTest.test_a_task_without_an_action_answer_is_read_as_a_refusal (0.000s)
FORGEL_TEST_EVENT {"duration": 7.7e-05, "status": "passed", "test": "tests.test_client_terminal_gate.FreeTextReadingTest.test_a_task_without_an_action_answer_is_read_as_a_refusal", "type": "test_finish"}
running tests.test_client_terminal_gate.FreeTextReadingTest.test_an_ordinary_answer_is_not_read_as_a_refusal
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_gate.FreeTextReadingTest.test_an_ordinary_answer_is_not_read_as_a_refusal", "type": "test_start"}
passed tests.test_client_terminal_gate.FreeTextReadingTest.test_an_ordinary_answer_is_not_read_as_a_refusal (0.000s)
running tests.test_client_terminal_gate.MissingCapabilityTest.test_a_missing_terminal_program_is_named
FORGEL_TEST_EVENT {"duration": 4.5e-05, "status": "passed", "test": "tests.test_client_terminal_gate.FreeTextReadingTest.test_an_ordinary_answer_is_not_read_as_a_refusal", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_gate.MissingCapabilityTest.test_a_missing_terminal_program_is_named", "type": "test_start"}
passed tests.test_client_terminal_gate.MissingCapabilityTest.test_a_missing_terminal_program_is_named (0.001s)
FORGEL_TEST_EVENT {"duration": 0.000955, "status": "passed", "test": "tests.test_client_terminal_gate.MissingCapabilityTest.test_a_missing_terminal_program_is_named", "type": "test_finish"}
running tests.test_client_terminal_gate.MissingCapabilityTest.test_a_missing_x11_library_is_named
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_gate.MissingCapabilityTest.test_a_missing_x11_library_is_named", "type": "test_start"}
passed tests.test_client_terminal_gate.MissingCapabilityTest.test_a_missing_x11_library_is_named (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000234, "status": "passed", "test": "tests.test_client_terminal_gate.MissingCapabilityTest.test_a_missing_x11_library_is_named", "type": "test_finish"}
running tests.test_client_terminal_gate.ProcessCleanupTest.test_a_leftover_process_is_found_and_cleared
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_gate.ProcessCleanupTest.test_a_leftover_process_is_found_and_cleared", "type": "test_start"}
passed tests.test_client_terminal_gate.ProcessCleanupTest.test_a_leftover_process_is_found_and_cleared (0.199s)
FORGEL_TEST_EVENT {"duration": 0.199272, "status": "passed", "test": "tests.test_client_terminal_gate.ProcessCleanupTest.test_a_leftover_process_is_found_and_cleared", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_gate.ProcessCleanupTest.test_a_terminated_session_ends_the_leader_and_its_children", "type": "test_start"}
running tests.test_client_terminal_gate.ProcessCleanupTest.test_a_terminated_session_ends_the_leader_and_its_children
passed tests.test_client_terminal_gate.ProcessCleanupTest.test_a_terminated_session_ends_the_leader_and_its_children (0.245s)
FORGEL_TEST_EVENT {"duration": 0.244689, "status": "passed", "test": "tests.test_client_terminal_gate.ProcessCleanupTest.test_a_terminated_session_ends_the_leader_and_its_children", "type": "test_finish"}
running tests.test_client_terminal_gate.QuestionListProgressTest.test_a_remaining_count_without_the_position_is_not_enough
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_gate.QuestionListProgressTest.test_a_remaining_count_without_the_position_is_not_enough", "type": "test_start"}
passed tests.test_client_terminal_gate.QuestionListProgressTest.test_a_remaining_count_without_the_position_is_not_enough (0.000s)
running tests.test_client_terminal_gate.QuestionListProgressTest.test_a_total_alone_is_not_the_position_and_remaining
FORGEL_TEST_EVENT {"duration": 0.000341, "status": "passed", "test": "tests.test_client_terminal_gate.QuestionListProgressTest.test_a_remaining_count_without_the_position_is_not_enough", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_gate.QuestionListProgressTest.test_a_total_alone_is_not_the_position_and_remaining", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 4.6e-05, "status": "passed", "test": "tests.test_client_terminal_gate.QuestionListProgressTest.test_a_total_alone_is_not_the_position_and_remaining", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_gate.QuestionListProgressTest.test_the_live_list_states_the_position_and_how_many_remain", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 3.9e-05, "status": "passed", "test": "tests.test_client_terminal_gate.QuestionListProgressTest.test_the_live_list_states_the_position_and_how_many_remain", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_gate.ScenarioDeclarationTest.test_an_unknown_scenario_is_refused", "type": "test_start"}
passed tests.test_client_terminal_gate.QuestionListProgressTest.test_a_total_alone_is_not_the_position_and_remaining (0.000s)
running tests.test_client_terminal_gate.QuestionListProgressTest.test_the_live_list_states_the_position_and_how_many_remain
passed tests.test_client_terminal_gate.QuestionListProgressTest.test_the_live_list_states_the_position_and_how_many_remain (0.000s)
running tests.test_client_terminal_gate.ScenarioDeclarationTest.test_an_unknown_scenario_is_refused
passed tests.test_client_terminal_gate.ScenarioDeclarationTest.test_an_unknown_scenario_is_refused (0.000s)
running tests.test_client_terminal_gate.ScenarioDeclarationTest.test_every_declared_scenario_is_an_executable_step
FORGEL_TEST_EVENT {"duration": 7.4e-05, "status": "passed", "test": "tests.test_client_terminal_gate.ScenarioDeclarationTest.test_an_unknown_scenario_is_refused", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_gate.ScenarioDeclarationTest.test_every_declared_scenario_is_an_executable_step", "type": "test_start"}
passed tests.test_client_terminal_gate.ScenarioDeclarationTest.test_every_declared_scenario_is_an_executable_step (0.000s)
running tests.test_client_terminal_gate.ScenarioDeclarationTest.test_the_declaration_matches_the_gate_scenarios_in_order
FORGEL_TEST_EVENT {"duration": 0.000334, "status": "passed", "test": "tests.test_client_terminal_gate.ScenarioDeclarationTest.test_every_declared_scenario_is_an_executable_step", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_gate.ScenarioDeclarationTest.test_the_declaration_matches_the_gate_scenarios_in_order", "type": "test_start"}
passed tests.test_client_terminal_gate.ScenarioDeclarationTest.test_the_declaration_matches_the_gate_scenarios_in_order (0.002s)
running tests.test_client_terminal_gate.ScenarioDeclarationTest.test_the_release_scenarios_are_declared_and_no_unstable_one_is
FORGEL_TEST_EVENT {"duration": 0.001571, "status": "passed", "test": "tests.test_client_terminal_gate.ScenarioDeclarationTest.test_the_declaration_matches_the_gate_scenarios_in_order", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_gate.ScenarioDeclarationTest.test_the_release_scenarios_are_declared_and_no_unstable_one_is", "type": "test_start"}
passed tests.test_client_terminal_gate.ScenarioDeclarationTest.test_the_release_scenarios_are_declared_and_no_unstable_one_is (0.001s)
FORGEL_TEST_EVENT {"duration": 0.001099, "status": "passed", "test": "tests.test_client_terminal_gate.ScenarioDeclarationTest.test_the_release_scenarios_are_declared_and_no_unstable_one_is", "type": "test_finish"}
running tests.test_client_terminal_gate.ScenarioSelectionTest.test_a_selection_sets_the_order_it_runs_in
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_gate.ScenarioSelectionTest.test_a_selection_sets_the_order_it_runs_in", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 0.000102, "status": "passed", "test": "tests.test_client_terminal_gate.ScenarioSelectionTest.test_a_selection_sets_the_order_it_runs_in", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_gate.ScenarioSelectionTest.test_an_empty_selection_is_the_whole_declared_set", "type": "test_start"}
passed tests.test_client_terminal_gate.ScenarioSelectionTest.test_a_selection_sets_the_order_it_runs_in (0.000s)
running tests.test_client_terminal_gate.ScenarioSelectionTest.test_an_empty_selection_is_the_whole_declared_set
passed tests.test_client_terminal_gate.ScenarioSelectionTest.test_an_empty_selection_is_the_whole_declared_set (0.000s)
FORGEL_TEST_EVENT {"duration": 7.9e-05, "status": "passed", "test": "tests.test_client_terminal_gate.ScenarioSelectionTest.test_an_empty_selection_is_the_whole_declared_set", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_gate.StateResetTest.test_the_snapshot_restores_changes_additions_and_removals", "type": "test_start"}
running tests.test_client_terminal_gate.StateResetTest.test_the_snapshot_restores_changes_additions_and_removals
passed tests.test_client_terminal_gate.StateResetTest.test_the_snapshot_restores_changes_additions_and_removals (0.006s)
FORGEL_TEST_EVENT {"duration": 0.006285, "status": "passed", "test": "tests.test_client_terminal_gate.StateResetTest.test_the_snapshot_restores_changes_additions_and_removals", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_gate.TerminalWaitBoundTest.test_a_wait_returns_as_soon_as_the_screen_appears", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 0.000146, "status": "passed", "test": "tests.test_client_terminal_gate.TerminalWaitBoundTest.test_a_wait_returns_as_soon_as_the_screen_appears", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_gate.TerminalWaitBoundTest.test_a_wait_that_times_out_returns_the_last_screen_promptly", "type": "test_start"}
running tests.test_client_terminal_gate.TerminalWaitBoundTest.test_a_wait_returns_as_soon_as_the_screen_appears
passed tests.test_client_terminal_gate.TerminalWaitBoundTest.test_a_wait_returns_as_soon_as_the_screen_appears (0.000s)
running tests.test_client_terminal_gate.TerminalWaitBoundTest.test_a_wait_that_times_out_returns_the_last_screen_promptly
passed tests.test_client_terminal_gate.TerminalWaitBoundTest.test_a_wait_that_times_out_returns_the_last_screen_promptly (0.203s)
FORGEL_TEST_EVENT {"duration": 0.203106, "status": "passed", "test": "tests.test_client_terminal_gate.TerminalWaitBoundTest.test_a_wait_that_times_out_returns_the_last_screen_promptly", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_questions.ClientQuestionCommandTest.test_an_empty_multi_select_answer_is_refused_and_asked_again", "type": "test_start"}
running tests.test_questions.ClientQuestionCommandTest.test_an_empty_multi_select_answer_is_refused_and_asked_again
passed tests.test_questions.ClientQuestionCommandTest.test_an_empty_multi_select_answer_is_refused_and_asked_again (0.022s)
FORGEL_TEST_EVENT {"duration": 0.022283, "status": "passed", "test": "tests.test_questions.ClientQuestionCommandTest.test_an_empty_multi_select_answer_is_refused_and_asked_again", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_questions.ClientQuestionCommandTest.test_the_answer_command_declines_a_question", "type": "test_start"}
running tests.test_questions.ClientQuestionCommandTest.test_the_answer_command_declines_a_question
passed tests.test_questions.ClientQuestionCommandTest.test_the_answer_command_declines_a_question (0.016s)
FORGEL_TEST_EVENT {"duration": 0.016383, "status": "passed", "test": "tests.test_questions.ClientQuestionCommandTest.test_the_answer_command_declines_a_question", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_questions.ClientQuestionCommandTest.test_the_answer_command_records_one_choice_and_returns_the_decision", "type": "test_start"}
running tests.test_questions.ClientQuestionCommandTest.test_the_answer_command_records_one_choice_and_returns_the_decision
passed tests.test_questions.ClientQuestionCommandTest.test_the_answer_command_records_one_choice_and_returns_the_decision (0.015s)
FORGEL_TEST_EVENT {"duration": 0.015397, "status": "passed", "test": "tests.test_questions.ClientQuestionCommandTest.test_the_answer_command_records_one_choice_and_returns_the_decision", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_questions.ClientQuestionCommandTest.test_the_questions_command_lists_the_pending_decisions_in_order", "type": "test_start"}
running tests.test_questions.ClientQuestionCommandTest.test_the_questions_command_lists_the_pending_decisions_in_order
passed tests.test_questions.ClientQuestionCommandTest.test_the_questions_command_lists_the_pending_decisions_in_order (0.015s)
FORGEL_TEST_EVENT {"duration": 0.015207, "status": "passed", "test": "tests.test_questions.ClientQuestionCommandTest.test_the_questions_command_lists_the_pending_decisions_in_order", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_questions.GateQuestionTest.test_an_approval_gate_is_never_a_question_and_gets_no_answer", "type": "test_start"}
running tests.test_questions.GateQuestionTest.test_an_approval_gate_is_never_a_question_and_gets_no_answer
passed tests.test_questions.GateQuestionTest.test_an_approval_gate_is_never_a_question_and_gets_no_answer (0.618s)
FORGEL_TEST_EVENT {"duration": 0.617992, "status": "passed", "test": "tests.test_questions.GateQuestionTest.test_an_approval_gate_is_never_a_question_and_gets_no_answer", "type": "test_finish"}
running tests.test_questions.PlannerQuestionTest.test_a_declined_planner_question_resumes_when_answered_later
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_questions.PlannerQuestionTest.test_a_declined_planner_question_resumes_when_answered_later", "type": "test_start"}
passed tests.test_questions.PlannerQuestionTest.test_a_declined_planner_question_resumes_when_answered_later (0.069s)
FORGEL_TEST_EVENT {"duration": 0.069235, "status": "passed", "test": "tests.test_questions.PlannerQuestionTest.test_a_declined_planner_question_resumes_when_answered_later", "type": "test_finish"}
running tests.test_questions.PlannerQuestionTest.test_a_direct_planner_question_is_recorded_and_pauses_no_plan
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_questions.PlannerQuestionTest.test_a_direct_planner_question_is_recorded_and_pauses_no_plan", "type": "test_start"}
passed tests.test_questions.PlannerQuestionTest.test_a_direct_planner_question_is_recorded_and_pauses_no_plan (0.031s)
FORGEL_TEST_EVENT {"duration": 0.031018, "status": "passed", "test": "tests.test_questions.PlannerQuestionTest.test_a_direct_planner_question_is_recorded_and_pauses_no_plan", "type": "test_finish"}
running tests.test_questions.PlannerQuestionTest.test_planning_resumes_from_the_recorded_owner_answer
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_questions.PlannerQuestionTest.test_planning_resumes_from_the_recorded_owner_answer", "type": "test_start"}
passed tests.test_questions.PlannerQuestionTest.test_planning_resumes_from_the_recorded_owner_answer (0.068s)
FORGEL_TEST_EVENT {"duration": 0.067593, "status": "passed", "test": "tests.test_questions.PlannerQuestionTest.test_planning_resumes_from_the_recorded_owner_answer", "type": "test_finish"}
running tests.test_questions.PlannerQuestionTest.test_the_planner_does_not_proceed_while_the_question_is_open
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_questions.PlannerQuestionTest.test_the_planner_does_not_proceed_while_the_question_is_open", "type": "test_start"}
passed tests.test_questions.PlannerQuestionTest.test_the_planner_does_not_proceed_while_the_question_is_open (0.045s)
FORGEL_TEST_EVENT {"duration": 0.044678, "status": "passed", "test": "tests.test_questions.PlannerQuestionTest.test_the_planner_does_not_proceed_while_the_question_is_open", "type": "test_finish"}
running tests.test_questions.PlannerQuestionTest.test_the_planner_records_its_question_and_resumes_with_the_answer
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_questions.PlannerQuestionTest.test_the_planner_records_its_question_and_resumes_with_the_answer", "type": "test_start"}
passed tests.test_questions.PlannerQuestionTest.test_the_planner_records_its_question_and_resumes_with_the_answer (0.084s)
FORGEL_TEST_EVENT {"duration": 0.084285, "status": "passed", "test": "tests.test_questions.PlannerQuestionTest.test_the_planner_records_its_question_and_resumes_with_the_answer", "type": "test_finish"}
running tests.test_questions.ProductQuestionTest.test_the_product_agent_reports_a_declined_decision
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_questions.ProductQuestionTest.test_the_product_agent_reports_a_declined_decision", "type": "test_start"}
passed tests.test_questions.ProductQuestionTest.test_the_product_agent_reports_a_declined_decision (0.019s)
FORGEL_TEST_EVENT {"duration": 0.018806, "status": "passed", "test": "tests.test_questions.ProductQuestionTest.test_the_product_agent_reports_a_declined_decision", "type": "test_finish"}
running tests.test_questions.ProductQuestionTest.test_the_product_agent_suspends_and_resumes_with_the_answer
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_questions.ProductQuestionTest.test_the_product_agent_suspends_and_resumes_with_the_answer", "type": "test_start"}
passed tests.test_questions.ProductQuestionTest.test_the_product_agent_suspends_and_resumes_with_the_answer (0.025s)
FORGEL_TEST_EVENT {"duration": 0.024904, "status": "passed", "test": "tests.test_questions.ProductQuestionTest.test_the_product_agent_suspends_and_resumes_with_the_answer", "type": "test_finish"}
running tests.test_questions.QuestionReportingTest.test_a_question_and_its_answer_survive_following_again
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_questions.QuestionReportingTest.test_a_question_and_its_answer_survive_following_again", "type": "test_start"}
passed tests.test_questions.QuestionReportingTest.test_a_question_and_its_answer_survive_following_again (0.620s)
FORGEL_TEST_EVENT {"duration": 0.620036, "status": "passed", "test": "tests.test_questions.QuestionReportingTest.test_a_question_and_its_answer_survive_following_again", "type": "test_finish"}
running tests.test_questions.QuestionReportingTest.test_a_question_raised_while_the_session_is_open_appears
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_questions.QuestionReportingTest.test_a_question_raised_while_the_session_is_open_appears", "type": "test_start"}
passed tests.test_questions.QuestionReportingTest.test_a_question_raised_while_the_session_is_open_appears (1.224s)
FORGEL_TEST_EVENT {"duration": 1.223773, "status": "passed", "test": "tests.test_questions.QuestionReportingTest.test_a_question_raised_while_the_session_is_open_appears", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_questions.QuestionReportingTest.test_a_session_following_every_project_reports_each_with_its_project", "type": "test_start"}
running tests.test_questions.QuestionReportingTest.test_a_session_following_every_project_reports_each_with_its_project
passed tests.test_questions.QuestionReportingTest.test_a_session_following_every_project_reports_each_with_its_project (0.014s)
FORGEL_TEST_EVENT {"duration": 0.014134, "status": "passed", "test": "tests.test_questions.QuestionReportingTest.test_a_session_following_every_project_reports_each_with_its_project", "type": "test_finish"}
running tests.test_questions.QuestionReportingTest.test_a_session_following_one_project_reports_only_its_questions
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_questions.QuestionReportingTest.test_a_session_following_one_project_reports_only_its_questions", "type": "test_start"}
passed tests.test_questions.QuestionReportingTest.test_a_session_following_one_project_reports_only_its_questions (0.620s)
FORGEL_TEST_EVENT {"duration": 0.61954, "status": "passed", "test": "tests.test_questions.QuestionReportingTest.test_a_session_following_one_project_reports_only_its_questions", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_questions.QuestionReportingTest.test_a_waiting_question_never_displaces_the_reported_work", "type": "test_start"}
running tests.test_questions.QuestionReportingTest.test_a_waiting_question_never_displaces_the_reported_work
passed tests.test_questions.QuestionReportingTest.test_a_waiting_question_never_displaces_the_reported_work (0.013s)
FORGEL_TEST_EVENT {"duration": 0.013071, "status": "passed", "test": "tests.test_questions.QuestionReportingTest.test_a_waiting_question_never_displaces_the_reported_work", "type": "test_finish"}
running tests.test_questions.QuestionReportingTest.test_an_answered_question_stops_waiting_and_is_no_longer_pending
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_questions.QuestionReportingTest.test_an_answered_question_stops_waiting_and_is_no_longer_pending", "type": "test_start"}
passed tests.test_questions.QuestionReportingTest.test_an_answered_question_stops_waiting_and_is_no_longer_pending (0.216s)
FORGEL_TEST_EVENT {"duration": 0.215899, "status": "passed", "test": "tests.test_questions.QuestionReportingTest.test_an_answered_question_stops_waiting_and_is_no_longer_pending", "type": "test_finish"}
running tests.test_questions.QuestionReportingTest.test_an_idle_session_reports_the_question_with_its_options
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_questions.QuestionReportingTest.test_an_idle_session_reports_the_question_with_its_options", "type": "test_start"}
passed tests.test_questions.QuestionReportingTest.test_an_idle_session_reports_the_question_with_its_options (0.012s)
FORGEL_TEST_EVENT {"duration": 0.011906, "status": "passed", "test": "tests.test_questions.QuestionReportingTest.test_an_idle_session_reports_the_question_with_its_options", "type": "test_finish"}
running tests.test_questions.QuestionReportingTest.test_several_pending_questions_are_reported_and_delivered_as_a_group
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_questions.QuestionReportingTest.test_several_pending_questions_are_reported_and_delivered_as_a_group", "type": "test_start"}
passed tests.test_questions.QuestionReportingTest.test_several_pending_questions_are_reported_and_delivered_as_a_group (0.220s)
FORGEL_TEST_EVENT {"duration": 0.220244, "status": "passed", "test": "tests.test_questions.QuestionReportingTest.test_several_pending_questions_are_reported_and_delivered_as_a_group", "type": "test_finish"}
running tests.test_questions.QuestionTest.test_a_chosen_option_is_delivered_with_its_label_and_description
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_questions.QuestionTest.test_a_chosen_option_is_delivered_with_its_label_and_description", "type": "test_start"}
passed tests.test_questions.QuestionTest.test_a_chosen_option_is_delivered_with_its_label_and_description (0.010s)
FORGEL_TEST_EVENT {"duration": 0.010039, "status": "passed", "test": "tests.test_questions.QuestionTest.test_a_chosen_option_is_delivered_with_its_label_and_description", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_questions.QuestionTest.test_a_declined_question_holds_and_then_settles_its_delivery", "type": "test_start"}
running tests.test_questions.QuestionTest.test_a_declined_question_holds_and_then_settles_its_delivery
passed tests.test_questions.QuestionTest.test_a_declined_question_holds_and_then_settles_its_delivery (0.012s)
FORGEL_TEST_EVENT {"duration": 0.012266, "status": "passed", "test": "tests.test_questions.QuestionTest.test_a_declined_question_holds_and_then_settles_its_delivery", "type": "test_finish"}
running tests.test_questions.QuestionTest.test_a_declined_question_tells_the_agent_no_decision_was_given
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_questions.QuestionTest.test_a_declined_question_tells_the_agent_no_decision_was_given", "type": "test_start"}
passed tests.test_questions.QuestionTest.test_a_declined_question_tells_the_agent_no_decision_was_given (0.010s)
FORGEL_TEST_EVENT {"duration": 0.010069, "status": "passed", "test": "tests.test_questions.QuestionTest.test_a_declined_question_tells_the_agent_no_decision_was_given", "type": "test_finish"}
running tests.test_questions.QuestionTest.test_a_granted_agent_puts_a_question_with_options_and_own_words
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_questions.QuestionTest.test_a_granted_agent_puts_a_question_with_options_and_own_words", "type": "test_start"}
passed tests.test_questions.QuestionTest.test_a_granted_agent_puts_a_question_with_options_and_own_words (0.009s)
FORGEL_TEST_EVENT {"duration": 0.008778, "status": "passed", "test": "tests.test_questions.QuestionTest.test_a_granted_agent_puts_a_question_with_options_and_own_words", "type": "test_finish"}
running tests.test_questions.QuestionTest.test_a_multi_select_answer_carries_the_chosen_options_in_order
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_questions.QuestionTest.test_a_multi_select_answer_carries_the_chosen_options_in_order", "type": "test_start"}
passed tests.test_questions.QuestionTest.test_a_multi_select_answer_carries_the_chosen_options_in_order (0.010s)
FORGEL_TEST_EVENT {"duration": 0.010076, "status": "passed", "test": "tests.test_questions.QuestionTest.test_a_multi_select_answer_carries_the_chosen_options_in_order", "type": "test_finish"}
running tests.test_questions.QuestionTest.test_a_single_select_answer_is_one_thing_and_text_is_carried_exactly
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_questions.QuestionTest.test_a_single_select_answer_is_one_thing_and_text_is_carried_exactly", "type": "test_start"}
passed tests.test_questions.QuestionTest.test_a_single_select_answer_is_one_thing_and_text_is_carried_exactly (0.011s)
FORGEL_TEST_EVENT {"duration": 0.010553, "status": "passed", "test": "tests.test_questions.QuestionTest.test_a_single_select_answer_is_one_thing_and_text_is_carried_exactly", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_questions.QuestionTest.test_an_agent_granted_later_can_ask_without_changing_the_mechanism", "type": "test_start"}
running tests.test_questions.QuestionTest.test_an_agent_granted_later_can_ask_without_changing_the_mechanism
passed tests.test_questions.QuestionTest.test_an_agent_granted_later_can_ask_without_changing_the_mechanism (0.009s)
FORGEL_TEST_EVENT {"duration": 0.00946, "status": "passed", "test": "tests.test_questions.QuestionTest.test_an_agent_granted_later_can_ask_without_changing_the_mechanism", "type": "test_finish"}
running tests.test_questions.QuestionTest.test_an_agent_without_the_capability_cannot_put_a_question
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_questions.QuestionTest.test_an_agent_without_the_capability_cannot_put_a_question", "type": "test_start"}
passed tests.test_questions.QuestionTest.test_an_agent_without_the_capability_cannot_put_a_question (0.009s)
FORGEL_TEST_EVENT {"duration": 0.00907, "status": "passed", "test": "tests.test_questions.QuestionTest.test_an_agent_without_the_capability_cannot_put_a_question", "type": "test_finish"}
running tests.test_questions.QuestionTest.test_an_answer_is_handed_over_once_its_whole_delivery_is_settled
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_questions.QuestionTest.test_an_answer_is_handed_over_once_its_whole_delivery_is_settled", "type": "test_start"}
passed tests.test_questions.QuestionTest.test_an_answer_is_handed_over_once_its_whole_delivery_is_settled (0.017s)
FORGEL_TEST_EVENT {"duration": 0.017049, "status": "passed", "test": "tests.test_questions.QuestionTest.test_an_answer_is_handed_over_once_its_whole_delivery_is_settled", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_questions.QuestionTest.test_an_answer_is_recorded_against_its_own_question_only", "type": "test_start"}
running tests.test_questions.QuestionTest.test_an_answer_is_recorded_against_its_own_question_only
passed tests.test_questions.QuestionTest.test_an_answer_is_recorded_against_its_own_question_only (0.016s)
running tests.test_questions.QuestionTest.test_an_empty_multi_select_answer_is_refused_and_the_question_stays
FORGEL_TEST_EVENT {"duration": 0.015548, "status": "passed", "test": "tests.test_questions.QuestionTest.test_an_answer_is_recorded_against_its_own_question_only", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_questions.QuestionTest.test_an_empty_multi_select_answer_is_refused_and_the_question_stays", "type": "test_start"}
passed tests.test_questions.QuestionTest.test_an_empty_multi_select_answer_is_refused_and_the_question_stays (0.012s)
FORGEL_TEST_EVENT {"duration": 0.012193, "status": "passed", "test": "tests.test_questions.QuestionTest.test_an_empty_multi_select_answer_is_refused_and_the_question_stays", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_questions.QuestionTest.test_only_a_granted_agent_receives_an_answer", "type": "test_start"}
running tests.test_questions.QuestionTest.test_only_a_granted_agent_receives_an_answer
passed tests.test_questions.QuestionTest.test_only_a_granted_agent_receives_an_answer (0.013s)
FORGEL_TEST_EVENT {"duration": 0.01262, "status": "passed", "test": "tests.test_questions.QuestionTest.test_only_a_granted_agent_receives_an_answer", "type": "test_finish"}
running tests.test_questions.QuestionTest.test_several_pending_questions_are_one_ordered_list_and_route
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_questions.QuestionTest.test_several_pending_questions_are_one_ordered_list_and_route", "type": "test_start"}
passed tests.test_questions.QuestionTest.test_several_pending_questions_are_one_ordered_list_and_route (0.017s)
FORGEL_TEST_EVENT {"duration": 0.01675, "status": "passed", "test": "tests.test_questions.QuestionTest.test_several_pending_questions_are_one_ordered_list_and_route", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_questions.QuestionTest.test_the_owner_typed_words_are_recorded_exactly_as_typed", "type": "test_start"}
running tests.test_questions.QuestionTest.test_the_owner_typed_words_are_recorded_exactly_as_typed
passed tests.test_questions.QuestionTest.test_the_owner_typed_words_are_recorded_exactly_as_typed (0.010s)
FORGEL_TEST_EVENT {"duration": 0.009715, "status": "passed", "test": "tests.test_questions.QuestionTest.test_the_owner_typed_words_are_recorded_exactly_as_typed", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_questions.QuestionTest.test_the_question_and_its_answer_stay_in_the_history_with_the_asker", "type": "test_start"}
running tests.test_questions.QuestionTest.test_the_question_and_its_answer_stay_in_the_history_with_the_asker
passed tests.test_questions.QuestionTest.test_the_question_and_its_answer_stay_in_the_history_with_the_asker (0.016s)
FORGEL_TEST_EVENT {"duration": 0.015706, "status": "passed", "test": "tests.test_questions.QuestionTest.test_the_question_and_its_answer_stay_in_the_history_with_the_asker", "type": "test_finish"}

----------------------------------------------------------------------
Ran 60 tests in 5.057s

OK
FORGEL_TEST_EVENT {"failed": 0, "passed": 60, "skipped": 0, "status": "passed", "terminated": 0, "type": "summary"}

```

## Actions

- list_files — Locate the declared real-terminal client e2e tests
- read_file: environment.yaml — Check declared e2e scenario list and commands
- run: ['bash', '-lc', 'wc -l tests/e2e/run_client_terminal_e2e.py tests/e2e/*.py | tail -30; ls tests/e2e'] — Size up the terminal e2e script and helpers
- bash: ls -la tests/e2e && wc -l tests/e2e/*.py — List the e2e tests directory and file sizes
- run: ['ls', '-la', 'tests/e2e'] — List the e2e tests directory
- run: ['wc', '-l', 'tests/e2e/run_client_terminal_e2e.py'] — Check the size of the terminal e2e runner
- search_files: question_list|task_accept|task_send_back|SCENARIOS|scenario @ tests/e2e/run_client_terminal_e2e.py — Locate scenario declarations and the pending-question scenarios
- search_files: question_list|task_accept|task_send_back @ tests/e2e/README.md — Find the documented declared scenarios and expectations
- read_file: tests/e2e/run_client_terminal_e2e.py — Read the runner main loop and scenario budget reporting
- read_file: tests/e2e/run_client_terminal_e2e.py — Read the pending-question scenarios and helpers
- search_files: def (_question_waited|_question_shown|_posed|_settle_questions|_answered_question|_delivered|_session|_wait|_ready|close)\b @ tests/e2e/run_client_terminal_e2e.py — Find the question and session helper definitions
- search_files: LIST_QUESTIONS|MULTI_QUESTION|QUESTION_FORM|QUESTION_AGENT @ tests/e2e/run_client_terminal_e2e.py — See the pending question fixture definitions
- read_file: tests/e2e/run_client_terminal_e2e.py — Read scenario steps setup, session helpers and question helpers
- read_file: tests/e2e/run_client_terminal_e2e.py — Read constants including budgets, question fixtures and timeouts
- search_files: def (client_root|install_client|prepare|question_ask|environment|hold_engine_daemon|engine_wrapper|display_number)\b|FORGEL_REPO_CODE @ tests/e2e/run_client_terminal_e2e.py — Find how the client is installed and the fixture prepared
- read_file: tests/e2e/run_client_terminal_e2e.py — Read the rest of the declared scenario list and imports
- read_file: tests/e2e/run_client_terminal_e2e.py — Read client installation, fixture preparation and environment setup
- read_file: tests/e2e/run_client_terminal_e2e.py — Read the task acceptance and send-back scenarios
- search_files: question_store|questions_pending|questions\.pending|question_asked|ask_question|multi_select @ src/forgel — Locate the engine's question mechanism and daemon hand-off
- read_file: docs/daemon-api.md — Read the documented daemon API contract
- read_file: src/forgel/api_questions.py — Read the engine's daemon API question hand-off implementation
- read_file: src/forgel/questions.py — Read the engine question store implementation
- search_files: def .*answer|operation == "answer"|HANDLED_OPERATIONS|question @ src/forgel/daemon_api.py — See daemon API dispatch and answer operation wiring
- run: ['grep', '-rn', 'HANDLED_OPERATIONS\\|"answer"', 'src/forgel'] — Find where the daemon API answer operation is served
- search_files: question|questions|answer @ src/forgel/forwarding.py — See how the daemon handles client operations including answer
- search_files: questions|question @ src/forgel/daemon.py — See how the daemon serves operations and events
- run: ['grep', '-rln', 'LIST_QUESTIONS\\|question_list\\|pending_questions\\|api_questions', 'tests'] — Find unit tests covering the question hand-off and the terminal scenario
- read_file: tests/e2e/terminal_driver.py — Read the terminal driver to understand bounded waits and failure behavior
- read_file: tests/test_daemon_questions_interrupt.py — Read existing unit tests for daemon question operations
- search_files: question|answer|def |EVENT @ src/forgel/event_stream.py — Inspect live event stream for question hand-off events
- run: ['python3', '-c', "import os; print(os.environ.get('FORGEL_REPO_CODE','')); print(os.path.exists('/code'))"] — Check whether the sibling client repository is mounted for the e2e run
- read_file: tests/e2e/scenario_progress.py — Read the progress reporting helper used by the runner
- read_file: src/forgel/forwarding.py — Read forwarding operation dispatch and mappings
- read_file: src/forgel/forwarding.py — Read daemon request handling including question operations
- read_file: src/forgel/client_cli.py — Read engine client CLI question list and answer implementation
- run: ['python3', '-c', "from pathlib import Path; r=Path('.').resolve(); print(r); print((r.parent/'code').is_dir(), (r.parent/'code'/'forgel_code').is_dir())"] — Check whether the sibling client repository is present for the e2e gate
- run: ['which', 'Xvfb', 'xterm'] — Check the real terminal capabilities available in the sandbox
- run: ['env', 'FORGEL_E2E_SCENARIOS=question_list', 'PYTHONPATH=src', 'python3', 'tests/e2e/run_client_terminal_e2e.py'] — Reproduce the pending-question scenario failure on the real terminal
- run: ['env', 'FORGEL_E2E_SCENARIOS=question_list,task_accept,task_send_back', 'PYTHONPATH=src', 'python3', 'tests/e2e/run_client_terminal_e2e.py'] — Run the declared pending-question, accept and send-back scenarios together
- run: ['env', 'PYTHONPATH=src', 'python3', 'tests/e2e/run_client_terminal_e2e.py'] — Run the full declared real-terminal scenario set to see where it stalls or fails
- search_files: def (wait_for|screen|close|press|type|resize|select|copy|scrolling|paste|kill_line|band)|timeout|while |except|Popen|terminate|kill @ tests/e2e/terminal_driver.py — Audit terminal driver waits and process cleanup for boundedness
- search_files: while |\.wait\(|subprocess\.run\(|time\.sleep|Popen|wait_for\( @ tests/e2e/run_client_terminal_e2e.py — Audit scenario waits and subprocess calls for unbounded waits
- read_file: tests/e2e/terminal_driver.py — Read Terminal start, close, interaction and wait_for implementation
- read_file: tests/e2e/run_client_terminal_e2e.py — Read GateError and check reporting helpers
- read_file: tests/e2e/terminal_driver.py — Read X11 interaction code for bounded waits and cleanup
- search_files: terminal\.wait_for\(|\.wait_for\( @ tests/e2e/run_client_terminal_e2e.py — Find wait_for calls whose timeout result may be ignored
- read_file: tests/e2e/run_client_terminal_e2e.py — Read engine helper subprocess calls for timeouts
- read_file: tests/e2e/run_client_terminal_e2e.py — Inspect wait loops and timeout behavior in activity helpers
- run: ['ls', '-la', 'docs/program/agent/20261224163420_make-the-declared-real-terminal-client-e.transcript.jsonl'] — Check whether an earlier transcript for this task exists
- run: ['wc', '-l', 'tests/e2e/run_client_terminal_e2e.py', 'tests/e2e/terminal_driver.py', 'src/forgel/api_questions.py', 'src/forgel/questions.py'] — Measure key files for recent changes context
- search_files: run_client_terminal_e2e|question_pick|task accept|send a task back|real-terminal @ tests/e2e/README.md — Check the documented declared scenario list for the real-terminal gate
- search_files: SCENARIOS|e2e_scenarios|run_client_terminal_e2e @ tests — Find unit tests asserting the declared scenario list matches environment.yaml
- read_file: tests/test_client_terminal_gate.py — Read the gate unit tests for declared set, progress and boundedness
- read_file: tests/test_client_terminal_decisions.py — Read the unit tests for task acceptance and send-back scenarios
- read_file: tests/test_client_terminal_behaviours.py — Read the terminal behaviour unit tests
- run: ['python3', '-m', 'unittest', 'tests.test_client_terminal_gate', 'tests.test_client_terminal_decisions', 'tests.test_client_terminal_behaviours', 'tests.test_daemon_questions_interrupt', 'tests.test_questions'] — Run the relevant unit tests to establish the current baseline
- search_files: Terminal\(|_second_session|_session\(|self\.work|close\(\) @ tests/e2e/run_client_terminal_e2e.py — Audit every terminal opened by scenarios and whether it is closed
- search_files: Popen|subprocess\.(run|Popen)\(|time\.sleep\([0-9]|while  @ tests/e2e/terminal_driver.py — Audit terminal driver process lifecycle and bounded loops
- read_file: tests/test_questions.py — Read question reporting tests to see the engine's hand-off to live clients
- search_files: QuestionReportingTest|report_question|questions.*report|def ask\b|questions @ tests/test_questions.py — Locate the question reporting test class
- read_file: tests/test_questions.py — Read question reporting tests and helpers
- search_files: question_settled|"question"|pending.*question|questions @ src/forgel/session.py — Inspect live session question hand-off events
- search_files: question_settled|questions|pending @ src/forgel/entry.py — Check CLI surface and live session wiring
- search_files: question_settled @ src/forgel — Locate the live question reporting implementation
- search_files: def open_session|event.*question|questions @ src/forgel/session.py — Read session event builder for question events
- read_file: src/forgel/live.py — Read live session question reporting contract and implementation
- search_files: question @ src/forgel/live.py — Find all question hand-off logic in live session
- run: ['ls', '-lT', 'src/forgel/questions.py', 'src/forgel/live.py', 'src/forgel/api_questions.py', 'tests/e2e/terminal_driver.py', 'tests/test_client_terminal_gate.py', 'tests/test_questions.py', 'docs/program/specs/20261224163420_make-the-declared-real-terminal-client-e.md'] — Check modification times of relevant files
- run: ['ls', '-lt', 'tests', 'src/forgel'] — See recently modified files to understand repository state
- search_files: class GateError|def add\(|def tail\(|def decision_reported|def drawn_text @ tests/e2e/run_client_terminal_e2e.py — Inspect GateError and check evidence helpers
- search_files: class GateError|def tail\( @ tests/e2e/terminal_driver.py — Check GateError definition in terminal driver
- read_file: tests/e2e/terminal_driver.py — Read GateError and tail definitions
- search_files: ^def add\(|add = |from terminal_driver import @ tests/e2e/run_client_terminal_e2e.py — Find check recording helper
- read_file: tests/e2e/run_client_terminal_e2e.py — Read decision outcome reading helpers
- read_file: tests/e2e/run_client_terminal_e2e.py — Read imports and add helper wiring
- search_files: def add\b|checks\.append @ tests/e2e — Locate the check recording function
- read_file: tests/e2e/gate_report.py — Read the check reporting helper
- search_files: scenario_progress|SCENARIO_START|question_list|question_list|bounded|wait_for|timeout|budget|cleanup|residual|process|gate_report|run_gate|GATE_BUDGET @ tests — Find existing unit tests for gate progress, bounded waits and cleanup
- search_files: tests\.e2e|run_client_terminal_e2e @ tests/test_e2e.py — Check repository-level e2e declaration tests
- run: ['grep', '-rn', 'run_client_terminal_e2e', 'tests/test_e2e.py', 'tests/test_test_progress.py', 'tests/test_client_terminal_verify.py', 'tests/test_client_terminal_project_modes.py', 'tests/test_client_terminal_identity.py', 'tests/test_client_terminal_resume.py', 'tests/test_client_terminal_work_state.py'] — See how other unit tests import and exercise the terminal runner
- read_file: tests/e2e/README.md — Read the real-terminal gate documentation and declared scenarios
- run: ["ls", "-t", "docs/program/specs"] — See recent specifications in this release for related work
- run: ['grep', '-rln', 'pending-question\\|question list\\|real-terminal', 'docs/program/specs'] — Find earlier specifications covering the same real-terminal scenarios
- run: ['find', 'docs/program/specs', '-name', '20261224*', '-maxdepth', '1'] — List today's specifications in this release
- run: ['find', 'docs/program/agent', '-name', '20261224*review.md', '-maxdepth', '1'] — See today's completed task reviews for repository state context
- read_file: docs/program/specs/20261224142159_a-forwarded-client-operation-never-hangs.md — Read the related earlier task specification
- read_file: docs/program/agent/20261224142159_a-forwarded-client-operation-never-hangs.review.md — Read the review outcome of the earlier related task
- read_file: tests/e2e/run_daemon_api_e2e.py — Read the daemon API gate's progress coverage and reversed-order replay pattern
- search_files: progress_coverage|reversed|signature|scenario_progress|BUDGET|RESET @ tests/test_daemon_api_e2e.py — Find unit tests for gate progress and order independence
- search_files: forgel-e2e|SCENARIO_START|FORGEL_SCENARIO_START|adapter @ src/forgel/test_wrapper.py — Inspect how the test wrapper adapter consumes scenario progress reports
- search_files: FORGEL_SCENARIO_START|SCENARIO_START|forgel-e2e @ tests — See existing tests for scenario progress reporting
- read_file: tests/e2e/run_client_terminal_e2e.py — Read question scenario helpers and delivered checks
- read_file: tests/e2e/run_client_terminal_e2e.py — Read remaining scenarios including free text, command, question and session exit
- read_file: src/forgel/live.py — Read the QuestionWatch implementation for pending-question hand-off
- read_file: tests/e2e/terminal_driver.py — Read Bridge state handling and reset
- read_file: tests/e2e/run_client_terminal_e2e.py — Inspect ignored wait_for at work_movement
- read_file: tests/e2e/run_client_terminal_e2e.py — Inspect ignored wait_for calls in resize/task list scenarios
- read_file: tests/e2e/run_client_terminal_e2e.py — Inspect session exit and question wait helpers
- search_files: for .* in .*:|while  @ tests/e2e/run_client_terminal_e2e.py — Scan loops that contain bounded waits for repeated timeout risk
- search_files: self\._wait\(|_prompted\(|_still\(|_settled\( @ tests/e2e/run_client_terminal_e2e.py — Find waits whose return values could be ignored
- read_file: tests/e2e/run_client_terminal_e2e.py — Inspect ignored wait in diff scenario
- read_file: tests/e2e/run_client_terminal_e2e.py — Inspect ignored wait in live progress scenario
- read_file: tests/e2e/run_client_terminal_e2e.py — Inspect resize_live checks and next scenarios
- search_files: Popen|daemon.*--|<.*daemon|daemon-run|run_daemon|--home @ src/forgel/daemon.py — See how the daemon process is spawned so cleanup can verify it is gone
- search_files: Popen|spawn|start_daemon|daemon.*background @ src/forgel/cli.py — Find daemon background process spawn command line
- read_file: src/forgel/daemon.py — Read daemon process identification and spawn command
- read_file: src/forgel/daemon.py — Read daemon spawn argv and environment
- write_file: tests/_tmp_question_screen_debug.py — Temporarily capture the live pending-question screen to tighten the gate check
- run: ['python3', '-m', 'unittest', 'tests._tmp_question_screen_debug'] — Capture the actual pending-question list screen from the real terminal
- delete_file: tests/_tmp_question_screen_debug.py — Remove the temporary debug test now that the screen was captured
- read_file: tests/test_questions.py — Read test_questions project case helpers for live sessions
- read_file: tests/e2e/run_control_e2e.py — Check how another e2e driver verifies process cleanup and scenario isolation
- edit_file: tests/e2e/terminal_driver.py — Import signal for bounded process-tree cleanup
- edit_file: tests/e2e/terminal_driver.py — Add bounded process-tree inspection and termination for terminal cleanup
- edit_file: tests/e2e/terminal_driver.py — Start display and terminal in their own sessions and clean up a failed startup
- edit_file: tests/e2e/terminal_driver.py — Read process errors safely when a terminal process was not created
- edit_file: tests/e2e/terminal_driver.py — Make terminal cleanup bounded and end the terminal session, children, display and pipes
- edit_file: tests/e2e/terminal_driver.py — Keep ended bounded and safe after close
- edit_file: tests/e2e/terminal_driver.py — Keep terminal ended check bounded and safe after cleanup
- edit_file: tests/e2e/terminal_driver.py — Enforce the wait limit strictly and return the last observed screen on timeout
- edit_file: tests/e2e/terminal_driver.py — Keep terminal window discovery bounded when the terminal exits
- edit_file: tests/e2e/run_client_terminal_e2e.py — State the run's setup, scroll and cleanup limits explicitly
- edit_file: tests/e2e/run_client_terminal_e2e.py — Bound the client environment creation
- edit_file: tests/e2e/run_client_terminal_e2e.py — Bound the fixture repository setup commands
- edit_file: tests/e2e/run_client_terminal_e2e.py — Add bounded verification that no process started by the run remains
- read_file: tests/e2e/run_client_terminal_e2e.py — Read scroll helpers for adding a wall-clock bound
- edit_file: tests/e2e/run_client_terminal_e2e.py — Bound scrolling by both wheel turns and elapsed time
- edit_file: tests/e2e/run_client_terminal_e2e.py — Bound scrolling back by elapsed time as well as wheel turns
- edit_file: tests/e2e/run_client_terminal_e2e.py — Bound scrolling home by elapsed time as well as wheel turns
- edit_file: tests/e2e/run_client_terminal_e2e.py — Fail a session start with observed evidence when the prompt never appears
- edit_file: tests/e2e/run_client_terminal_e2e.py — Return whether the question screen showed every required part
- edit_file: tests/e2e/run_client_terminal_e2e.py — Report a missed awaited screen as a failed check with observed evidence
- edit_file: tests/e2e/run_client_terminal_e2e.py — Report a session that never returns to its ready prompt as a failed check with observed screen
- edit_file: tests/e2e/run_client_terminal_e2e.py — Stop the question-pick scenario cleanly after a bounded missed screen
- edit_file: tests/e2e/run_client_terminal_e2e.py — Stop the typed-question scenario cleanly after a bounded missed screen
- edit_file: tests/e2e/run_client_terminal_e2e.py — Stop the multi-select question scenario cleanly after a bounded missed screen
- edit_file: tests/e2e/run_client_terminal_e2e.py — Tighten the position/remaining check and stop cleanly when an answer never settles
- edit_file: tests/e2e/run_client_terminal_e2e.py — Report a missed answer during work movement instead of ignoring the wait
- edit_file: tests/e2e/run_client_terminal_e2e.py — Stop the history setup after a bounded missed answer instead of consuming the budget
- edit_file: tests/e2e/run_client_terminal_e2e.py — Fail resize_live with observed evidence when the awaited work never appears
- edit_file: tests/e2e/run_client_terminal_e2e.py — Fail resize_cleanup with observed evidence when the awaited working state never appears
- edit_file: tests/e2e/run_client_terminal_e2e.py — Fail the interrupt scenario with observed evidence when the request never starts
- read_file: tests/e2e/run_client_terminal_e2e.py — Read the current run_gate implementation before hardening the scenario loop
- read_file: tests/e2e/run_client_terminal_e2e.py — Read the rest of run_gate
- edit_file: tests/e2e/run_client_terminal_e2e.py — Guarantee every scenario reports an outcome, cleans up and continues after any failure
- edit_file: tests/e2e/run_client_terminal_e2e.py — Make the pending-question position and remaining check a testable judgement
- edit_file: tests/e2e/run_client_terminal_e2e.py — Use the tested judgement for the pending-question list progress
- edit_file: tests/test_client_terminal_gate.py — Import the new cleanup and question-list judgement helpers for unit tests
- edit_file: tests/test_client_terminal_gate.py — Add unit tests for bounded waits, process cleanup and the question-list progress judgement
- edit_file: tests/test_questions.py — Test engine hand-off, per-question answering and grouped delivery of several pending questions
- edit_file: tests/test_questions.py — Import Any for the new live question reporting test
- edit_file: tests/test_questions.py — Keep the multi-select test answer as the chosen option
- run: ['python3', '-m', 'unittest', 'tests.test_client_terminal_gate', 'tests.test_questions'] — Run the new unit tests for cleanup, bounded waits and question hand-off
- run: ['ps', '-axo', 'pid=,ppid=,sid=,stat='] — Check the process table columns available on this system
- edit_file: tests/e2e/terminal_driver.py — Use a portable process tree query without the platform-specific session column
- run: ['python3', '-m', 'unittest', 'tests.test_client_terminal_gate', 'tests.test_questions'] — Re-run the unit tests after fixing the portable process tree query
- run: ['env', 'FORGEL_E2E_SCENARIOS=question_list,task_accept,task_send_back', 'PYTHONPATH=src', 'python3', 'tests/e2e/run_client_terminal_e2e.py'] — Verify the pending-question, accept and send-back scenarios still pass with the hardened gate and cleanup check
- run: ['env', 'FORGEL_E2E_SCENARIOS=task_send_back,startup_identity,question_list,task_accept', 'PYTHONPATH=src', 'python3', 'tests/e2e/run_client_terminal_e2e.py'] — Verify the scenarios pass in another order and leave no processes behind
- search_files: ps.*-axo|\"ps\"|ps -A|_process_tokens|proc.*cmdline @ src/forgel — Check how the engine queries processes portably
- search_files: ps -axo|\"ps\"|proc @ tests/e2e — Check existing e2e process inspection portability
- run: ['grep', '-n', 'self\\.terminal\\|self\\.xvfb\\|self\\._x\\|self\\.window', 'tests/e2e/terminal_driver.py'] — Check all uses of the now optional terminal process attributes
- edit_file: tests/e2e/README.md — Document the pending-question list's visible progress and options
- edit_file: tests/e2e/README.md — Document the gate's per-scenario reporting, bounded waits and cleanup behaviour
- write_file: tests/_tmp_failure_debug.py — Temporarily verify that a failing scenario does not stop later declared scenarios
- run: ['python3', '-m', 'unittest', 'tests._tmp_failure_debug'] — Verify the hardened gate continues to the remaining declared scenarios after a failure
- delete_file: tests/_tmp_failure_debug.py — Remove the temporary failure-injection test
- run: ['env', 'PYTHONPATH=src', 'python3', 'tests/e2e/run_client_terminal_e2e.py'] — Verify the complete declared real-terminal scenario set still passes within budget with the hardened gate
- run: ['python3', '-m', 'unittest', 'tests.test_client_terminal_gate', 'tests.test_client_terminal_behaviours', 'tests.test_client_terminal_decisions', 'tests.test_client_terminal_verify', 'tests.test_client_terminal_project_modes', 'tests.test_client_terminal_identity', 'tests.test_client_terminal_resume', 'tests.test_client_terminal_work_state', 'tests.test_questions', 'tests.test_daemon_questions_interrupt'] — Run the relevant unit suites after the engine and gate changes
- edit_file: tests/e2e/terminal_driver.py — Detect a dead display as a named failure and never touch a gone connection
- edit_file: tests/e2e/terminal_driver.py — Turn every terminal interaction on a dead display into a named failure instead of a crash or hang
- edit_file: tests/e2e/terminal_driver.py — Check the display before reading its colours
- edit_file: tests/e2e/terminal_driver.py — Check the display before a clipboard copy
- edit_file: tests/test_client_terminal_gate.py — Import io for the dead-display failure test
- edit_file: tests/test_client_terminal_gate.py — Test that a dead display becomes a named failure with its observed error
- write_file: tests/_tmp_dead_display_debug.py — Temporarily verify that killing the real display yields a named failure and clean cleanup
- run: ["python3", "-m", "unittest", "tests._tmp_dead_display_debug"] — Verify a dead real display fails the check instead of ending the run
- run: ['python3', '-m', 'unittest', 'tests._tmp_dead_display_debug'] — Verify a dead real display fails the check instead of ending the run
- write_file: tests/_tmp_dead_display_debug.py — Temporarily verify that killing the real display yields a named failure and clean cleanup
- run: ['python3', '-m', 'unittest', 'tests._tmp_dead_display_debug'] — Verify a dead real display fails the check instead of ending the run
- delete_file: tests/_tmp_dead_display_debug.py — Remove the temporary dead-display verification test
- run: ["env", "FORGEL_E2E_SCENARIOS=task_send_back,session_exit,question_list,startup_identity,task_accept", "PYTHONPATH=src", "python3", "tests/e2e/run_client_terminal_e2e.py"] — Verify session exit, the question list and both decisions still pass after the dead-display guard
- run: ['env', 'FORGEL_E2E_SCENARIOS=task_send_back,session_exit,question_list,startup_identity,task_accept', 'PYTHONPATH=src', 'python3', 'tests/e2e/run_client_terminal_e2e.py'] — Verify session exit, the question list and both decisions still pass after the dead-display guard
- run: ['python3', '-m', 'unittest', 'tests.test_client_terminal_gate', 'tests.test_questions'] — Run the added and changed unit tests one final time
