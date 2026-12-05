# Task Spec: Identitätsblock und Bereichsfarben im echten Terminal prüfen

## Document Information

| Field | Value |
|-------|-------|
| Feature | Identitätsblock und Bereichsfarben im echten Terminal prüfen |
| Project | — |
| Task | `20261205175634_identit-tsblock-und-bereichsfarben-im-ec` |
| Plan | `20261205174242_rework-the-forgel-code-terminal-client-s` |
| Repository | `main` |
| Status | Specification |
| Version | 1.0.0 |
| Created | 2026-12-05T17:56:34+00:00 |
| Source | Plan `20261205174242_rework-the-forgel-code-terminal-client-s` |
| Author | Forgel requirements writer |

## Research

—

## Overview

The product's real-terminal end-to-end verification does not exercise the new startup screen: nothing in it observes that a session opens with an ASCII logo together with the engine version and the Forgel Code version, and nothing observes that the current project, the task list, the current work and the input window are drawn in distinguishable colours with a visible border around the input window. The identity block and the visual separation of the screen's regions therefore ship unproven, and a later change could remove either without any run going red — while the same run must remain able to fail on the earlier terminal defects of repeated status output, a vanishing selection and a delayed keystroke, and must never pass on a skipped step or on stand-in input.

**Outcome:** The real-terminal end-to-end verification that the product carries launches the real client in a real terminal session, observes on its startup screen an ASCII logo together with the engine's own reported version and the running client's own version, and observes that the current project, the task list, the current work and the input window are each drawn in a colour distinguishable from the other three with a visible border around the input window. The same run still fails when the status message is printed again, when a mouse selection disappears or cannot be copied, and when a typed character does not appear immediately; no step of it is skipped, left pending or served by simulated input, a stub screen or a recorded transcript; every previously covered scenario keeps running and passing; and the result states what was observed so the evidence can be reviewed.

## Product Intent

Forgel Code should behave like a polished terminal application rather than a console that dumps engine output: on start the owner immediately sees the product's identity and the versions in play, and can tell the screen's regions apart at a glance instead of reading one undifferentiated stream of text, while typing, scrolling, selecting and copying behave exactly as in a normal terminal application.

## User Experience

The owner starts the client in a real terminal and the first screen shows an ASCII logo next to the engine version and the Forgel Code version; the current project, the task list, the current work and the bordered input window are distinguishable at a glance by colour, so the owner always knows where they are typing. Nothing about that first screen disturbs the terminal: no status line repeats while scrolling or selecting, the selection stays highlighted and can be copied, and characters appear as they are typed. These are exactly the observations the client's real-terminal verification makes, so a regression in any of them turns the run red instead of reaching the owner.

## Roadmap

—

## Goals

- The real-terminal verification observes and judges the startup identity block: an ASCII logo with the engine version and the Forgel Code version.
- The same verification observes and judges that the current project, the task list, the current work and the input window are drawn in distinguishable colours with a visible border around the input window.
- The verification keeps failing on repeated status output, a vanished selection and a delayed keystroke, and demonstrably fails when the logo, a version, a distinct colour or the input border is missing.
- No step is skipped, left pending or served by stand-in input, and every previously covered scenario keeps running and passing.

## Non-Goals

- Changing how the engine records, orders or counts tasks and projects
- Delivering or changing the client's own screen drawing — the lettering of the logo, the actual colour values or the border rendering — which is the client's half of the milestone
- Redesigning the dialog, the answers, the diffs or the markdown rendering beyond the separation asked for
- Any change to the scripted or non-interactive output of the client
- Adding new commands or changing existing ones
- Prescribing how the terminal session is hosted or how the screen is captured

## User Decisions

| ID | Decision | Source |
|----|----------|--------|
| — | Startup must not print the entire history of completed tasks as one continuous list; instead there is a dedicated section of at most two rows showing the current task, the last completed task with a count of completed tasks and the next queued task with a count of the remaining queued tasks. | D-028, owner's message remark 1 |
| — | The task section shows only tasks of the current project; when no project is selected it says so instead of showing tasks of other projects. | D-029, owner's message remark 1 |
| — | On start the client shows an ASCII logo together with the engine version and the Forgel Code version. | D-030, owner's message remark 2 |
| — | The screen's regions — current project, task list, input window and current work — are made visibly distinct with different colours, and the input window has a border. | D-031, owner's message remark 3 |
| — | The client is a thin UI over the engine: it does not call the model, read project files or run checks itself, and the engine's facts are consumed as they are. | D-002 and D-012, user 2026-11-16 |
| — | The client must be usable in a real terminal: no repeated status output on scrolling or selection, no selection that disappears, and no visible typing delay. | D-018, owner message 2026-12-02 |
| — | Verification must be a full end-to-end run in a real terminal covering the main usage scenarios — typing text, entering commands, scrolling, selection and copying, diffs, markdown and the other answer formats. | D-019, owner message 2026-12-02 |
| — | Verification on stubs or simulated input does not count; the real client's terminal handling must be exercised. | D-020, owner message 2026-12-02 |
| — | Changing the engine itself is permitted in this line of work when it is required to reach the agreed terminal experience. | D-022 and D-026, owner: «Да можешь менять движок в этом релизе если это требуется» |

## Functional Requirements

- **FR-1**: Startup identity block: the product's real-terminal end-to-end verification exercises the real client in a real terminal session and judges the startup screen that session produces.
- **FR-2**: Startup identity block: the verification confirms that the startup screen shows an ASCII logo together with the engine version and the Forgel Code version.
- **FR-3**: Startup identity block: the versions accepted as correct are the version the engine reports about itself and the version of the client that is actually running; fixed or pre-recorded text is never accepted as evidence of either.
- **FR-4**: Startup identity block: the verification fails, naming the missing element, when the logo, the engine version or the client version is absent from the startup screen, or when a shown version differs from the value that element reports about itself.
- **FR-5**: Visual separation of the screen's regions: the verification confirms that the current project, the task list, the current work and the input window are drawn in colours mutually distinguishable between the four, judged on what the real client actually writes into the real terminal session.
- **FR-6**: Visual separation of the screen's regions: the verification confirms that the input window is enclosed by a visible border in the same session.
- **FR-7**: Visual separation of the screen's regions: the verification fails when any two of the four regions are drawn in the same colour, or when the border around the input window is missing.
- **FR-8**: Visual separation of the screen's regions: the verification fails with a stated reason, instead of passing, when the terminal session it runs in cannot display colour.
- **FR-9**: Earlier terminal defects stay red: the verification fails when the status message is printed again on scrolling, on mouse selection, on copying or on window resizing.
- **FR-10**: Earlier terminal defects stay red: the verification fails when a mouse selection disappears and the selected text cannot be copied.
- **FR-11**: Earlier terminal defects stay red: the verification fails when a typed character does not appear immediately.
- **FR-12**: Real session only: the startup-screen and visual-separation checks are exercised in the same real terminal session as the interaction checks.
- **FR-13**: Real session only: a step that is skipped, marked pending or not exercised makes the run fail rather than pass.
- **FR-14**: Real session only: simulated input, a stub or fake screen, a recorded transcript, or any other path that bypasses the client's own terminal handling is never accepted as evidence, and a run relying on it fails.
- **FR-15**: Coverage is kept: the checks already delivered for the compact working-state section of the selected project remain in place and keep passing in the same run.
- **FR-16**: Coverage is kept: the checks for typing, scrolling, selection and copying, for answers containing diffs and formatted markdown and code, for long output, for multi-line input and for continuing a previous session remain in place and keep passing in the same run.
- **FR-17**: Coverage is kept: no existing verification scenario is removed, disabled, skipped or relaxed by this work, and the set of exercised scenarios does not shrink.
- **FR-18**: Coverage is kept: the verification result states what was observed on the startup screen — the logo, both versions, the colours of the four regions and the border around the input window — so the observation can be reviewed as evidence rather than assumed.

## User Stories

- As the owner, I want the real-terminal verification to observe that a session opens with the logo and both versions, so that the identity block cannot silently disappear from a release.
- As the owner, I want the verification to observe that the project, the task list, the current work and the input window are drawn in distinct colours with a bordered input window, so that a screen that blurs together again is caught before it reaches me.
- As the owner, I want the same run to keep going red when the status repeats, the selection vanishes or a keystroke lags, so that those defects cannot come back unnoticed.
- As the owner, I want the run to refuse to pass on a skipped step or on stand-in input, so that a green result means the real client was actually exercised.
- As the owner, I want all previously covered scenarios to keep running in the same verification, so that adding the startup checks does not quietly drop the rest.

## Acceptance Criteria

- **AC-1**: Startup identity block: the verification passes and, in that same run, the first screen of the real terminal session shows an ASCII logo together with the engine version and the Forgel Code version.
- **AC-2**: Startup identity block: the two versions on screen match the version the engine reports about itself and the version of the client that is running, and a run in which either shown version differs from its reported value fails.
- **AC-3**: Startup identity block: a run in which the logo or either version is absent from the startup screen fails with a reason naming the missing element.
- **AC-4**: Visual separation of the screen's regions: the run passes only when the current project, the task list, the current work and the input window are each drawn in a colour distinguishable from the colours of the other three, judged on what the real client writes into the real terminal session.
- **AC-5**: Visual separation of the screen's regions: the run passes only when the input window is enclosed by a visible border in the same session.
- **AC-6**: Visual separation of the screen's regions: a run in which two of the four regions share a colour, or in which the border around the input window is missing, fails.
- **AC-7**: Visual separation of the screen's regions: a run in a terminal session that cannot display colour fails with a stated reason instead of passing.
- **AC-8**: Earlier terminal defects stay red: a run in which scrolling, mouse selection, copying or window resizing prints the status message again fails.
- **AC-9**: Earlier terminal defects stay red: a run in which a mouse selection disappears or the selected text cannot be copied fails.
- **AC-10**: Earlier terminal defects stay red: a run in which a typed character does not appear immediately fails.
- **AC-11**: Real session only: the startup-screen and visual-separation checks are exercised in the same real terminal session as the interaction checks, and a run in which any of them is skipped, left pending or served by simulated input, a stub screen or a recorded transcript fails instead of passing.
- **AC-12**: Coverage is kept: the working-state section checks of the selected project run in the same verification and pass.
- **AC-13**: Coverage is kept: the checks for typing, scrolling, selection and copying, for answers containing diffs and formatted markdown and code, for long output, for multi-line input and for continuing a previous session run in the same verification and pass.
- **AC-14**: Coverage is kept: the verification exercises at least the scenarios it exercised before this change, with none removed, disabled or relaxed, as established by review of the change.
- **AC-15**: Coverage is kept: the verification result states the observed logo, both versions, the colours of the four regions and the border around the input window, and review of that result confirms the observations were made in the real terminal session rather than assumed.

## Work Packages

### 1. Startup identity block observed on a real terminal session
- Startup identity block: the product's real-terminal end-to-end verification exercises the real client in a real terminal session and judges the startup screen that session produces.
- Startup identity block: the verification confirms that the startup screen shows an ASCII logo together with the engine version and the Forgel Code version.
- Startup identity block: the versions accepted as correct are the version the engine reports about itself and the version of the client that is actually running; fixed or pre-recorded text is never accepted as evidence of either.
- Startup identity block: the verification fails, naming the missing element, when the logo, the engine version or the client version is absent from the startup screen, or when a shown version differs from the value that element reports about itself.
- Startup identity block: the verification passes and, in that same run, the first screen of the real terminal session shows an ASCII logo together with the engine version and the Forgel Code version.
- Startup identity block: the two versions on screen match the version the engine reports about itself and the version of the client that is running, and a run in which either shown version differs from its reported value fails.
- Startup identity block: a run in which the logo or either version is absent from the startup screen fails with a reason naming the missing element.

### 2. Screen regions are visually separable and the input window is bordered
- Visual separation of the screen's regions: the verification confirms that the current project, the task list, the current work and the input window are drawn in colours mutually distinguishable between the four, judged on what the real client actually writes into the real terminal session.
- Visual separation of the screen's regions: the verification confirms that the input window is enclosed by a visible border in the same session.
- Visual separation of the screen's regions: the verification fails when any two of the four regions are drawn in the same colour, or when the border around the input window is missing.
- Visual separation of the screen's regions: the verification fails with a stated reason, instead of passing, when the terminal session it runs in cannot display colour.
- Visual separation of the screen's regions: the run passes only when the current project, the task list, the current work and the input window are each drawn in a colour distinguishable from the colours of the other three, judged on what the real client writes into the real terminal session.
- Visual separation of the screen's regions: the run passes only when the input window is enclosed by a visible border in the same session.
- Visual separation of the screen's regions: a run in which two of the four regions share a colour, or in which the border around the input window is missing, fails.
- Visual separation of the screen's regions: a run in a terminal session that cannot display colour fails with a stated reason instead of passing.

### 3. The earlier terminal defects keep failing the run
- Earlier terminal defects stay red: the verification fails when the status message is printed again on scrolling, on mouse selection, on copying or on window resizing.
- Earlier terminal defects stay red: the verification fails when a mouse selection disappears and the selected text cannot be copied.
- Earlier terminal defects stay red: the verification fails when a typed character does not appear immediately.
- Earlier terminal defects stay red: a run in which scrolling, mouse selection, copying or window resizing prints the status message again fails.
- Earlier terminal defects stay red: a run in which a mouse selection disappears or the selected text cannot be copied fails.
- Earlier terminal defects stay red: a run in which a typed character does not appear immediately fails.

### 4. Only a real, complete terminal session counts
- Real session only: the startup-screen and visual-separation checks are exercised in the same real terminal session as the interaction checks.
- Real session only: a step that is skipped, marked pending or not exercised makes the run fail rather than pass.
- Real session only: simulated input, a stub or fake screen, a recorded transcript, or any other path that bypasses the client's own terminal handling is never accepted as evidence, and a run relying on it fails.
- Real session only: the startup-screen and visual-separation checks are exercised in the same real terminal session as the interaction checks, and a run in which any of them is skipped, left pending or served by simulated input, a stub screen or a recorded transcript fails instead of passing.

### 5. Existing coverage is preserved and the observation is evidenced
- Coverage is kept: the checks already delivered for the compact working-state section of the selected project remain in place and keep passing in the same run.
- Coverage is kept: the checks for typing, scrolling, selection and copying, for answers containing diffs and formatted markdown and code, for long output, for multi-line input and for continuing a previous session remain in place and keep passing in the same run.
- Coverage is kept: no existing verification scenario is removed, disabled, skipped or relaxed by this work, and the set of exercised scenarios does not shrink.
- Coverage is kept: the verification result states what was observed on the startup screen — the logo, both versions, the colours of the four regions and the border around the input window — so the observation can be reviewed as evidence rather than assumed.
- Coverage is kept: the working-state section checks of the selected project run in the same verification and pass.
- Coverage is kept: the checks for typing, scrolling, selection and copying, for answers containing diffs and formatted markdown and code, for long output, for multi-line input and for continuing a previous session run in the same verification and pass.
- Coverage is kept: the verification exercises at least the scenarios it exercised before this change, with none removed, disabled or relaxed, as established by review of the change.
- Coverage is kept: the verification result states the observed logo, both versions, the colours of the four regions and the border around the input window, and review of that result confirms the observations were made in the real terminal session rather than assumed.

## Scope Boundaries

- Extending the product's real-terminal end-to-end verification to observe the startup identity block — an ASCII logo with the engine version and the Forgel Code version — on a real terminal session of the real client
- Extending the same verification to observe that the current project, the task list, the current work and the input window are drawn in mutually distinguishable colours, and that the input window is enclosed by a visible border
- Keeping the run red for repeated status output, a vanished selection and a delayed keystroke, and proving that it goes red for a missing logo, a missing or wrong version, a shared colour and a missing input border
- Keeping the already delivered working-state section checks and the interaction, answer-format and session checks in the same run without removing, disabling or relaxing any of them
- Reporting in the verification result what was observed on the startup screen so the evidence can be reviewed
- Changing how the engine records, orders or counts tasks and projects
- Delivering or changing the client's own screen drawing — the lettering of the logo, the actual colour values or the border rendering — which is the client's half of the milestone
- Redesigning the dialog, the answers, the diffs or the markdown rendering beyond the separation asked for
- Any change to the scripted or non-interactive output of the client
- Adding new commands or changing existing ones
- Prescribing how the terminal session is hosted or how the screen is captured

## Risks

- The client half of the milestone may not be present in the stack when the verification runs; the run then correctly fails and this task cannot be accepted until the client work lands, which stalls the milestone.
- Observing the screen can itself perturb it — re-reading, resizing or waiting for output can reintroduce repeated status printing or clear the selection and make the run flaky.
- A flaky end-to-end run is never a pass, so flakiness surfaces as a stalled task rather than an accepted one.
- Colour assertions can be fooled by a terminal that silently drops colour or misreports its capability, producing either a false pass or a misleading failure; an incapable session is therefore treated as a failure.
- Comparing the displayed versions with what the engine and the client report ties the run to output not produced by the startup screen itself, so a change on either side can break the run for reasons unrelated to the screen.
- The added startup observations lengthen the run and may exceed the time the release allows for verification.
- Covering the identity block and the region colours while the working-state section is freshly delivered risks asserting on a screen whose ordering still shifts between passes.
- The engine and the client evolve independently, so a run can be green against one client build and red against the next without any change to the verification.

## Open Questions

- None.

## Assumptions

- The client's half of the milestone — an ASCII logo, both versions on the startup screen, distinct region colours and a bordered input window — is delivered as part of the product and is present in the stack when this verification runs.
- The engine version shown is the one the engine reports about itself; the Forgel Code version shown is the one belonging to the client that is actually running.
- The startup screen is what the client draws when the session opens, and the verification observes it in the same session it then uses for typing, scrolling, selecting and copying.
- Colour distinction is judged on what the installed client actually writes into the real terminal session, because a terminal keeps no readable record of past cell colours.
- The verification session is one that can display colour; the client's degraded appearance on a terminal without colour support is not exercised here.
- The lettering of the logo is the client's own brand mark; this task confirms its presence, not its shape.
- The compact working-state section and its checks were delivered in the earlier round of the same milestone and are present in the run this task extends.

## Related Documents

- docs/program/decisions.md
- docs/program/state.md
- PLAN.md
- FORGEL.md

## Revision History

- 1.0.0 — initial specification: extend the product's real-terminal end-to-end verification to observe the startup identity block and the visual separation of the screen's regions while keeping the run red on repeated status output, a vanished selection and a delayed keystroke.
- 1.1.0 — grouped requirements and acceptance into five cohesive work packages, each covering at most four acceptance criteria, and removed implementation detail from requirements, acceptance, constraints, goals and risks.
- 1.2.0 — gave every work package an explicit title and restated the specification without implementation detail.
