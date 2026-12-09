# Task Review: Release audit: Starting the client in a folder that lies in no repository attached to a project

- Task: `20261209161049_release-audit-starting-the-client-in-a-f`
- Project: `forgel-1d2bf685`
- Verdict: **PASS**
- Finished: 2026-12-09T16:46:10+00:00

## Summary

The attributed change makes the engine's own answer about the project it is working on include release work, not only running/review tasks: a project whose release the train is advancing, preparing or finalizing now counts as the engine's active project, so a session started outside every attached repository can inherit it, and the engine still reports no project when neither tasks nor releases are active. The real-terminal driver establishes that situation deliberately (every fixture task parked, a release of the selected project in progress) and asserts both the engine's answer and the client's screen, adds a named exercised-and-passing report entry, and tightens the previously passing inherited-project step rather than weakening it, while the no-project step now also parks releases and asserts the engine names no project. The matching CHANGELOG and tests/e2e/README wording describes the changed behaviour accurately, unit coverage is extended in tests/test_project_resolution.py, and no test was removed or weakened. QA reports the repository gate plus the real-terminal e2e command passing, so the previously required terminal behaviours keep passing in the same run. I found no logical error, security issue, unrelated file, or requirement gap.

## Requirements

- FR-1: Whenever a session runs, the engine makes the project it is currently working on available for that session, or states explicitly that it has none.: pass — active_project now treats a project whose release is running, ready or finalizing as the engine's work in progress, and still answers none when neither tasks nor releases are active.
- FR-2: The engine distinguishes how the active project came to be active (folder, engine, explicit choice) and makes that distinction available together with the project.: pass — The engine's project-for-folder and active-project answers stay separate; the driver queries the engine's active answer explicitly and the existing folder/engine/explicit distinction remains, with the terminal step requiring the screen to state the origin.
- FR-3: When the folder yields no attached project and the engine has no current project, the engine states that no project is active instead of a placeholder, a default name or another project's identity.: pass — The no_project step parks tasks and unfinished releases, then asserts the engine reports no project; project_resolution returns None in that case.
- FR-4: For the rest of a session the active project stays as first reported unless the owner chooses otherwise, and only that project's tasks and work state are reported.: pass — Unchanged session stability and project-scoped task listing; the driver's no-project and second-project steps keep checking that no foreign task is named.
- FR-5: An explicit selection during a session replaces the earlier project for the rest of that session, is reported as explicit, and only that project's tasks and work state remain.: pass — Covered by the existing explicit-selection step and the attributed unit tests in tests/test_project_resolution.py, which the repository gate runs green.
- FR-6: The real terminal verification covers a session started in a folder in no project-attached place while the engine is working on a project, and requires that project as active with the origin stated as from the engine.: pass — engine_project now parks every task, starts a release of the selected project, starts the client in the neutral fixture and requires the project row plus the engine-origin statement.
- FR-7: That verification passes only when the project is active and labelled as coming from the engine; it fails when no project is shown, another project is shown, or the origin is not stated.: pass — The step keeps the wanted/unwanted project rows and origin-row assertions, and adds a direct engine-answer assertion, so a regression in the release-based answer turns the run red.
- FR-8: The same verification covers a session where neither the folder nor the engine yields a project and requires a plain no-project statement with no tasks of other projects.: pass — no_project clears the session project, parks all fixture work and releases, and keeps the plain no-project and no-foreign-task assertions.
- FR-9: That verification drives the real interactive terminal program in an actual terminal session, with no stand-in for input or screen.: pass — Per tests/e2e/README.md the driver runs the installed client on xterm over Xvfb with real keystrokes, pointer drags, wheel and resize events, reading judgements from the terminal's own screen and selections; the attributed change adds no fake screen or simulated input.
- FR-10: Every terminal behaviour already required still works and none is removed, skipped or weakened.: pass — No existing step is deleted; the changed steps gain assertions, and QA reports the full real-terminal run plus the repository gate passing.
- AC-1: Starting in a folder inside an attached project reports that project as active with the origin 'from the folder', judged by the repository test gate.: pass — Existing covered behaviour; the task test command passed and the folder-derived step is untouched by this diff.
- AC-2: Starting in a folder in no attached project while the engine is working on a project reports that project as active with the origin 'from the engine', judged by the repository test gate.: pass — Engine answer now includes release work; the repository gate passes with the attributed unit tests.
- AC-3: Starting where neither the folder nor the engine yields a project reports no active project, judged by the repository test gate.: pass — The no_project step asserts the engine names no project while all fixture work and releases are parked; gate passed.
- AC-4: An explicit choice during a session replaces the earlier project for the rest of that session and is reported as explicit, judged by the repository test gate.: pass — Existing explicit-selection coverage remains in force in the unit tests the gate runs.
- AC-5: In the real terminal verification started outside every attached project, the engine's project appears as active and is stated to come from the engine, judged by the repository test gate.: pass — engine_project establishes a running release with every task parked and requires the project row and engine-origin row; the real-terminal command passed.
- AC-6: In the same run a session with no project from folder or engine states plainly that no project is active and shows no tasks of other projects, judged by the repository test gate.: pass — no_project keeps the plain-statement and no-foreign-task assertions and adds the engine-side no-project assertion.
- AC-7: The run reports the inherited-project situation as exercised and passing; a run leaving it unexercised does not satisfy it, judged by the repository test gate.: pass — The step reports named results ('the engine reports the project whose release it is working on while no task runs', and the screen step), so the situation is explicitly exercised and reported.
- AC-8: Review confirms the verification drove the real interactive terminal program in an actual terminal session, with no stand-in for the owner's input or the screen, judged by review.: pass — The diff adds no simulated input or recorded screen; the driver launches the installed client on a real terminal emulator and judges the terminal's own rendered screen and clipboard, which QA exercised successfully.
- AC-9: Every terminal behaviour already required still passes in the same verification run, judged by the repository test gate.: pass — No step was removed or skipped; the real-terminal command passed in QA.
- Documentation is accurate text judged by reading, with no test or automated check required for it (D-106).: pass — The CHANGELOG and tests/e2e/README.md wording matches the delivered behaviour; no test reads those documents.

## Blocking

- none

## Test Removals

- none


