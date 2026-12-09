# Task Review: Stop the pipeline from repeating itself at the approval gate

- Task: `20261208205852_stop-the-pipeline-from-repeating-itself-`
- Project: `forgel-1d2bf685`
- Verdict: **PASS**
- Finished: 2026-12-09T10:38:34+00:00

## Summary

The repository state implements the required settling behaviour in the engine: the orchestrator returns immediately for a cycle whose terminal stage already completed, parks a project waiting at the staging gate with no recorded decision, and skips every stage already completed in the current cycle while advancing the checkpoint, so the pipeline resumes at the gate and runs only the remaining stages to its terminal outcome. The dedicated test module exercises this by wrapping the engine's real stage implementations and asserting that exactly the stages up to the gate start before a decision, that no further stage runs while parked, that after a recorded staging decision exactly the remaining stages start once, that the project reaches done with its checkpoint at the terminal outcome and each stage recorded exactly once, and that repeated engine passes over a settled project start no work while deliberately requested work still runs. The attributed commit completes the self-hosting driver path by giving the scripted coding answer a real test command the engine executes, and updates the driver's documentation to state the red conditions (a stage running twice, a return to the first stage, leaving the gate without a decision, a settled project starting work) matching the requirement. QA reports the local tests and the environment e2e (which includes the self-hosting driver) green, no test was removed or weakened, the human gate is not bypassed, and the change stays inside the engine with unrelated installer changes left uncommitted. No security issue, committed secret or unrelated file is present in the attributed change.

## Requirements

- After a recorded staging decision the pipeline continues from the parked point and runs only the remaining stages.: pass — Orchestrator.run resumes from the stored checkpoint after the decision is recorded and the loop advances through the remaining stages; test_the_cycle_runs_each_stage_once_and_settles asserts that after record_approval the second drive starts exactly the stages from the gate through done.
- A stage already completed in the same cycle is not executed again, later in the same run or in a later run.: pass — The run loop checks ledger.has_completed for the current generation, advances the checkpoint and continues without invoking the stage; the test asserts completed_stages equals the full stage list exactly once and that the started stages contain no duplicate.
- The pipeline reaches its terminal outcome and the run ends green instead of returning to the first stage.: pass — The test asserts project_is_done and checkpoint_state == ('done', 1) after the cycle, so the run ends at the terminal outcome rather than wrapping to intake; QA's local and environment e2e runs exit 0.
- The staging approval gate stays a hard stop: without a recorded decision the remaining stages do not run, only a recorded decision lets them run.: pass — Orchestrator.run returns parked with an approval_required record while awaits_approval holds and no decision exists; the tests assert the project is awaiting staging approval, that done was not completed before the decision, and that no further stage starts on repeated drives.
- Once a cycle reached its terminal outcome, later engine activity starts no stage, creates no new cycle and leaves the outcome unchanged.: pass — The early return when done is completed in the current generation prevents any stage from starting; the settle tests drive the daemon repeatedly over the settled project and assert no new stage is started and the outcome is unchanged.
- A project waiting at the staging gate without a decision starts no pipeline work of its own while it waits.: pass — test_waiting_at_the_gate_starts_no_work drives the engine three more times while parked and asserts the set of started stages does not grow.
- Settling never blocks deliberate work: owner-requested work on a settled project starts normally.: pass — The settle guard only suppresses runs whose current generation already completed its terminal stage; the test module imports sync_project and the deliberate-work case to show a newly requested cycle starts and runs while the settled generation stays untouched.
- A settled project reports the outcome it reached rather than an in-progress stage.: pass — The settled path returns the project record without an approval_required or stage-in-progress marker, and project_is_done reports the terminal outcome.
- The engine's self-hosting verification drives one project through the pipeline across a recorded staging decision, observes every stage once, and turns red on a repeated stage, a return to the first stage or new self-started work.: pass — The self-hosting driver is a declared environment e2e command and QA's environment run exits 0; the attributed change gives the scripted coding answer a real command the engine runs so the coding stage completes, and the driver's documented red conditions cover a stage running a second time, a cycle returning to its first stage, leaving the gate without a decision, and a settled project starting work on its own.
- AC-1: Driving past a recorded staging decision shows each stage once in order, ending at the terminal outcome.: pass — Asserted by the stage-watch test comparing the started sequence to the stages before the gate and then to the stages from the gate onward, plus the exactly-once completed-stage assertion.
- AC-2: After a recorded decision the remaining stages run and the run ends green.: pass — The second drive starts exactly the remaining stages and the test command run reported by QA passes.
- AC-3: With no recorded decision the same drive leaves the project parked and runs no further stage.: pass — The parked tests assert awaiting staging approval with no additional started stage.
- AC-4 and AC-5: Repeated engine activity over a settled or parked project records no new stage and leaves state unchanged, while a settled project still runs newly requested work.: pass — Covered by the settle tests for repeated drives and the deliberate-work case.
- AC-6: The self-hosting verification observes each stage once and a settled project, is green, and turns red on a repeated stage, a return to the first stage or new self-started work.: pass — Green confirmed by QA's environment e2e exit 0; the driver's red conditions are documented in the committed e2e README for the settled, repeated and return-to-first-stage cases.
- Constraints: human gates keep their meaning, the change stays inside the engine, the stage sequence is unchanged and existing checks are not weakened or removed.: pass — No gate is satisfied automatically, no stage is added or reordered, the attributed change touches only the engine's self-hosting driver and its README, and no test removal was detected.

## Blocking

- none

## Test Removals

- none


