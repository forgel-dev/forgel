# Task Review: Verify live progress, in-flight indicator, resize, bounded startup and task list in a real terminal

- Task: `20261214190835_verify-live-progress-in-flight-indicator`
- Project: `forgel-1d2bf685`
- Verdict: **FAIL**
- Finished: 2026-12-15T14:41:11+00:00

## Summary

The real-terminal scenarios are wired into the declared gate and QA reports the environment e2e and task test command passing, but this is a verification-only task and the diff also changes product behaviour in src/forgel/chat.py and src/forgel/client_cli.py: it adds runtime-operation step reporting, rewrites step pairing, adds a polling release-stage reporter and adds new task-detail fields. The specification assumes the engine-side activity stream and the other verified behaviours were delivered earlier and forbids reworking or reimplementing them; instead this change adds the missing engine behaviour so the new scenarios can pass. That makes the verification self-fulfilling and turns away work that should have produced a missing-evidence failure or been a separate product task.

## Requirements

- FR-1: Real interactive terminal drives the real client and real engine through the client's own interface, with no stub or simulated input.: pass — The existing real-terminal harness and the added scenarios use the installed client and the real engine; no stub/fake-screen path was introduced.
- FR-2: Continuous display of runtime and model actions, including concrete work actions and their results, without further owner requests.: pass — The live_activity scenario and runtime step reporting produce this behaviour; the environment e2e gate passed.
- FR-3: Task status changes and release stage transitions appear continuously from submission onwards.: pass — The scenario and the new release-stage reporting exercise these messages; the gate passed.
- FR-4: The live display keeps updating with several distinct successive actions over time.: pass — The live_activity scenario checks successive action entries; the gate passed.
- FR-5: A persistent indicator names the current action after submission and before answer content.: pass — The in_flight_indicator scenario exercises the delayed request and the current-action label.
- FR-6: The indicator changes with the action and disappears in idle state.: pass — The in_flight_indicator scenario checks the changing action and its disappearance.
- FR-7: Repeated resizes leave exactly one clean input border and no stray fragments.: pass — The resize_live scenario resizes during input and live work content and checks the frame.
- FR-8: Startup history is bounded while logo, both versions and distinct regions remain.: pass — The bounded_history scenario exercises a long stored history and checks the startup screen.
- FR-9: Task list is structured, coloured by status, marks the active task, and does not expand requirements in the list.: pass — The task_list scenario checks compact entries and no expanded requirements.
- FR-10: Selecting one task shows only its name, status and requirements document.: pass — The task_list scenario selects a task and checks its detail; the new task_view fields provide the data.
- FR-11: Verification fails rather than passes when a behaviour is absent or has regressed.: fail — The behaviours are added or completed by the same change, so the gate does not establish that the previously delivered product contained them; missing behaviour is converted into implementation rather than a verification failure.
- FR-12: New scenarios belong to the declared real-terminal gate and run whenever that gate runs.: pass — environment.yaml adds live_activity, in_flight_indicator, task_list, bounded_history and resize_live to the declared scenario list.
- FR-13: Previously declared real-terminal scenarios keep their behaviour.: pass — All previous scenario names remain in environment.yaml and no test removal was reported.
- AC-1: Declared gate completes and captured session shows the real client against the real engine.: pass — QA reports the environment e2e command passing with exit 0.
- AC-2: Captured session shows runtime/model actions, results, task status changes and release stage transitions without further requests.: pass — Covered by the new live_activity scenario and passed the gate.
- AC-3: Captured session shows several distinct successive actions rather than one block.: pass — Checked by the live_activity scenario.
- AC-4: Persistent indicator names the current action and changes as work moves on.: pass — Checked by the in_flight_indicator scenario.
- AC-5: Indicator disappears once the request is handled and the client is idle.: pass — Checked by the in_flight_indicator scenario.
- AC-6: Repeated resizes show a single clean input border with no stray frame characters.: pass — Checked by the resize_live scenario.
- AC-7: Startup shows bounded history with logo, both versions and coloured regions.: pass — Checked by the bounded_history scenario.
- AC-8: Task list shows structured status-coloured entries, active task and current action, with no requirements expanded.: pass — Checked by the task_list scenario.
- AC-9: Selecting a task shows only that task's name, status and requirements document.: pass — Checked by the task_list scenario.
- AC-10: Removing or breaking any of the five behaviours, or running without evidence, makes verification fail.: fail — The same change introduces the runtime/release reporting and task-detail fields, so verification does not prove a pre-existing product state and does not fail on their absence as a verification-only task requires.
- AC-11: No previously declared scenario is removed, skipped or weakened, and the client's visible behaviour is otherwise unchanged.: fail — Previous scenarios were retained, but the product changes alter client-visible output by adding runtime/release step events and changing step pairing; this is beyond verification.
- AC-12: Repository tests and declared scenarios pass, and new scenarios are in the declared real-terminal gate.: pass — QA reports the task test command and environment e2e gate passing; the new scenario names are in environment.yaml.
- Non-goal/assumption: The task only exercises and proves the five behaviours delivered earlier; it does not rework or reimplement them.: fail — src/forgel/chat.py and src/forgel/client_cli.py add product behaviour rather than only verification, contradicting the task's stated scope and assumption.
- Non-goal: Do not change the terminal client's own implementation in the sibling client repository.: pass — No sibling-repository change is present in the attributed diff.
- Documentation accuracy: tests/e2e/README.md describes the verification behaviour without volatile implementation details and without documentation-reading tests.: pass — The README addition describes observable verification outcomes; no documentation-reading test is visible in the attributed change.

## Blocking

- Scope violation: this verification-only task modifies product behaviour in src/forgel/chat.py and src/forgel/client_cli.py, adding runtime-operation step reporting, rewritten step matching, a release-stage polling reporter and new task-detail fields. The specification states that the engine-side activity stream and the five behaviours were delivered earlier and that the task only exercises and proves them; implementing the missing behaviour in the same task makes the new real-terminal scenarios self-fulfilling and contradicts FR-11/AC-10 rather than letting the verification fail on missing evidence.

## Test Removals

- none


