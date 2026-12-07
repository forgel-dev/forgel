# Task Review: Resolve the client's active project automatically at startup

- Task: `20261207111152_resolve-the-client-s-active-project-auto`
- Project: `forgel-1d2bf685`
- Verdict: **FAIL**
- Finished: 2026-12-07T12:49:05+00:00

## Summary

The change adds an automatic project resolution with an origin label, a plain no-project statement, updated documentation and new unit tests, and QA reports the repository and environment gates passing. However, the delivered behaviour documented in README and CHANGELOG gives a project selected explicitly in a previous session precedence over the startup folder, so opening the client in a folder of an attached repository does not show that folder's project for a returning owner. That contradicts the specification's precedence (folder rule first; an explicit switch wins only for the rest of its session) and leaves FR-1/AC-1 unmet for a common case. The documentation also presents the folder attachment as something established by a prior explicit selection in that place, which means an attached repository never used through the client does not resolve from the folder, again against the folder rule.

## Requirements

- FR-1: A folder inside a repository attached to a project is shown as the active project without any manual selection step.: fail — README and CHANGELOG state that a project the owner selected explicitly 'is kept and wins over everything else' at session start, and CHANGELOG states the folder project is used only 'otherwise'. A previously stored selection therefore suppresses the folder rule. The documentation also describes the folder attachment as created by a previous explicit selection in that working place, so a repository attached to a project but never selected through the client does not resolve from the folder.
- FR-2: The folder-derived project is the session's project from start-up, and header, work-state section and task list show it immediately.: fail — For the folder case this depends on FR-1; when a stored explicit selection exists the header and work state speak about that other project instead.
- FR-3: A folder-derived project takes precedence over an engine-inherited project, deterministically.: pass — Documentation and the resolution flow place the startup folder before the engine.
- FR-4: Outside any attached repository, the engine's current project is shown as active.: pass — The engine inheritance path and its 'inherited from the engine' wording are documented and implemented.
- FR-5: When neither the folder nor the engine yields a project, the client states plainly that no project is active and shows no other project's tasks or work state.: pass — The project line carries a plain no-project statement, and the work-state section already handles the no-project case; tests cover the regions.
- FR-6: The resolved project is the single project of the session; header, work-state section, task list and engine requests all concern it.: pass — The session keeps one project and scopes engine calls to it; the documented scope is consistent.
- FR-7: An explicit switch during the session replaces the resolved project for the rest of the session and is not overwritten by the folder or the engine.: pass — The switch path is implemented and documented as overriding later folder/engine results. The implementation additionally keeps the selection across sessions, which affects FR-1/AC-1 but does not by itself break the in-session rule.
- FR-8: The screen distinguishes a project taken from the startup folder from one inherited from the engine, and explains why the project is shown.: pass — Dedicated 'from the startup folder' and 'inherited from the engine' wordings exist in all four message languages.
- FR-9: When the engine's current project or the folder's attachment cannot be determined, the client says so plainly instead of guessing.: pass — A dedicated 'active project could not be determined' message and failure field exist.
- FR-10 / AC-9: The client's documentation describes the folder rule, the inherited project, the no-project case, the precedence and the explicit switch as delivered behaviour, accepted by reading the text.: fail — README covers all five topics, but it documents an explicit-selection precedence that contradicts the specified precedence and the folder rule, and it describes the folder attachment as dependent on a prior selection in the place. The documentation is therefore inaccurate against the specification.
- AC-1: Starting inside a folder of an attached repository shows that project as active with no manual action, and header, work-state section and task list speak about it.: fail — The documented 'explicit selection kept and wins over everything else' rule means a returning owner opening the client in an attached folder sees the previously selected project instead, with no folder resolution.
- AC-2: The folder-derived project is already active when the screen first appears.: pass — Resolution runs before the first paint and the origin is recorded before drawing; the screen shows the resolved project from the start.
- AC-3: When the startup folder and the engine offer different projects, the folder's project is shown.: pass — The folder-before-engine precedence is stated and implemented.
- AC-4: Starting outside every attached repository shows the engine's current project as active.: pass — The inheritance path is documented and implemented.
- AC-5: When neither source yields a project, no other project's tasks or work state appear anywhere on screen.: pass — A plain no-project statement exists and the work-state section suppresses tasks for the no-project state.
- AC-6: After resolution, everything asked of and displayed by the session concerns the one project.: pass — Engine calls are scoped to the resolved project and the display uses it consistently.
- AC-7: An explicit switch during the session replaces the automatic project for the rest of the session and is not overwritten.: pass — The switch overrides later automatic results; persistence beyond the session is additional behaviour, not a failure of this criterion.
- AC-8: The screen states whether the project came from the startup folder or was inherited from the engine, and states plainly when either cannot be determined.: pass — Distinct origin wordings and an explicit failure wording are present.

## Blocking

- A project selected explicitly in a previous session is kept and wins over the startup folder (README 'Active project' and CHANGELOG), so starting the client in a folder of an attached repository shows the stored project instead of that folder's project, contradicting FR-1, FR-2 and AC-1 and the specification's precedence where the folder decides and an explicit switch wins only for the rest of its own session.
- The folder rule is documented as relying on a project selected earlier in that working place ('selecting a project inside a working place records that project for the place ... so the next session started there finds it'), so a repository attached to a project that was never selected through the client does not resolve from the startup folder, which is the common case the specification requires.

## Test Removals

- none


