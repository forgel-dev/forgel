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
