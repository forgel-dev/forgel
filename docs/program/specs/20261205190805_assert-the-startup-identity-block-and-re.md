# Task Spec: Assert the startup identity block and region colours in the real-terminal end-to-end run

## Document Information

| Field | Value |
|-------|-------|
| Feature | Assert the startup identity block and region colours in the real-terminal end-to-end run |
| Project | — |
| Task | `20261205190805_assert-the-startup-identity-block-and-re` |
| Plan | `20261205185120_rework-the-forgel-code-terminal-client-s` |
| Repository | `main` |
| Status | Specification |
| Version | 1.0.0 |
| Created | 2026-12-05T19:08:05+00:00 |
| Source | Plan `20261205185120_rework-the-forgel-code-terminal-client-s` |
| Author | Forgel requirements writer |

## Research

—

## Overview

The client's real-terminal end-to-end run proves typing, commands, scrolling, selection and copying, diffs and markdown, but it asserts nothing about the startup identity block or about the screen regions being visually separated. The owner has just reported that the client shows no product identity or versions and that its regions are one undifferentiated stream of text, and the run cannot tell that apart from a correct screen. A missing logo, a wrong or absent version, four regions drawn in one colour, or an input window without a border can therefore ship while the run stays green.

**Outcome:** The client's existing real-terminal end-to-end run judges what the terminal actually shows on opening: the product's text-art logo together with the engine version and the client's own version, four screen regions (current project, task list, current work, input window) displayed in colours that differ from one another, and the input window enclosed by a visible border. Each of these is a named step whose evidence is the observed screen, and each is red when the element is missing, unreadable or identical to another region. The run keeps failing on repeated status output, a vanishing selection and a delayed keystroke, and its selection-and-copy coverage now also includes a selection over the identity block and a selection crossing a section border.

## Product Intent

Forgel Code should behave like a polished terminal application rather than a console that dumps engine output. On start the owner should immediately see the product identity and the versions in play, and should be able to tell the screen regions apart at a glance instead of reading one undifferentiated stream of text. The project's own real-terminal run must be the thing that proves it, because the owner has already been shipped a client that looked wrong in a real terminal while the checks were green.

## User Experience

The owner opens Forgel Code in a normal terminal. The first screen carries the product's text-art logo and both versions, the engine's and the client's; the current project, the task list, the current work and the input window look like four different areas rather than one block of text, and the input window sits inside a visible border so it is obvious where typing goes. When the owner later reads the report of the project's real-terminal run, they see the logo, both versions, the colour observed for each region and the observed border recorded as evidence taken from the terminal itself.

## Roadmap

—

## Goals

- Prove, from the terminal's own rendering, that the client opens with a text-art logo and both versions.
- Prove that the current project, the task list, the current work and the input window are visually distinct by colour and that the input window has a border.
- Prove it with the project's existing real-terminal end-to-end run against the installed client and the real engine, not with a new harness.
- Keep that run failing on repeated status output, a vanishing selection and a delayed keystroke.

## Non-Goals

- Choosing, changing or reviewing the client's logo artwork, palette, wording or layout.
- Asserting the content of the compact work-state section, which belongs to its own task in the same release.
- Changing how the engine or the client reports its own version.
- Adding a second terminal run, a new harness or any new user surface for the client.
- Changing the client's scripted or non-interactive output.
- Changing engine behaviour, the engine's facts about tasks and projects, or any release version.
- Adding or requiring any automated check that reads a documentation file.

## User Decisions

| ID | Decision | Source |
|----|----------|--------|
| — | Startup must not print the entire history of completed tasks as one continuous list; instead there is a dedicated section of the screen of at most two rows showing the current task, the last completed task with a completed count when there are any, and the next task in the queue with a remaining-queued count when there are any. | docs/program/decisions.md D-028 and D-032 (owner message 'Замечания по Forgel Code', item 1) |
| — | The task section shows only tasks of the current project; when no project is selected it says so instead of showing tasks of other projects. | docs/program/decisions.md D-029 and D-033 (owner message 'Замечания по Forgel Code', item 1) |
| — | On start the client shows an ASCII logo together with the engine version and the Forgel Code version. | docs/program/decisions.md D-030 and D-034 (owner message 'Замечания по Forgel Code', item 2) |
| — | The screen's regions — current project, task list, input window and current work — are made visibly distinct with different colours, and the input window has a border. | docs/program/decisions.md D-031 and D-035 (owner message 'Замечания по Forgel Code', item 3) |
| — | The reported terminal defects must be fixed rather than worked around: the status message is not reprinted on almost any terminal action, a selection stays put so text can be copied, and typed input is not delayed. | docs/program/decisions.md D-018 (owner message, 2026-12-02) |
| — | Verification must be a full end-to-end run in a real terminal covering the main usage scenarios — typing text, entering commands, scrolling, selection and copying, different answer formats such as diffs and markdown, and everything else in the requirements. | docs/program/decisions.md D-019 (owner message, 2026-12-02) |
| — | Verification on stubs or simulated input does not count; the real client's terminal handling must be exercised. | docs/program/decisions.md D-020 (owner message, 2026-12-02) |

## Functional Requirements

- **FR-1**: Startup identity — the client's real-terminal end-to-end run must assert, on the first screen of the freshly started installed client and before any keystroke, that the screen shows the product's text-art logo together with the engine version and the client's own version, and must report that assertion as its own named step whose evidence is the observed screen.
- **FR-2**: Startup identity — the run must judge the logo as text art drawn over at least two consecutive non-blank rows, must accept any artwork the client draws, and must fail when the logo is absent or reduced to a single plain line of text.
- **FR-3**: Startup identity — the run must obtain the engine version from the engine running in the same stack and the client version from the client installed for that same run, compare each with the value shown on the first screen, and be able to say which displayed value is the engine's and which is the client's; a displayed value that is missing, empty or different makes the step fail.
- **FR-4**: Screen regions — the run must assert on the live screen of the running client that the current project region, the task list region, the current work area and the input window are displayed in colours that differ from one another, judged by what the terminal displays for those regions and never by a setting held inside the client.
- **FR-5**: Screen regions — the run must assert that the input window is enclosed by a visible border drawn around it on the screen.
- **FR-6**: Screen regions — the run must record, for each of the four regions, which region it identified and which colour it observed there, and must fail with the observed screen recorded when a region cannot be identified, when two regions show the same colour, or when the input window has no border.
- **FR-7**: Earlier regressions — the same run must still fail when the client prints its status message again while the state is unchanged, including on scrolling, on mouse selection and on window resize.
- **FR-8**: Earlier regressions — the same run must still fail when a mouse selection vanishes after release or after the pointer moves, and the text the terminal copies must still be exactly the selected text; this coverage must now include a selection made over the startup identity block and a selection that crosses a section border.
- **FR-9**: Earlier regressions — the same run must still fail when a typed character does not appear immediately.
- **FR-10**: Real evidence only — the identity and region assertions must be executed inside that one existing real-terminal run, against the installed client and the real engine in a single session, with no second surface, stub, fake screen, recorded transcript or simulated input standing in for any part of them; a step that cannot be exercised must make the run red rather than be skipped.

## User Stories

- As the product owner, I want the project's real-terminal run to tell me that my client opens with its logo and both versions and that I can tell the screen regions and the input window apart, so that a startup screen I cannot read or identify never reaches me again.

## Acceptance Criteria

- **AC-1**: Startup identity — starting the installed client in the run's real terminal and reading the screen back yields the product's text-art logo over at least two non-blank rows together with a clearly labelled engine version and client version, and the run reports this as a passing named step whose evidence is the observed screen.
- **AC-2**: Startup identity — the engine version and the client version shown on that screen are identical to the versions the real engine and the installed client report in the same run.
- **AC-3**: Startup identity — when the logo or either version is absent from the startup screen, the run reports that identity step as failed, never as skipped or absent, and the run as a whole is red.
- **AC-4**: Screen regions — on the real terminal the current project region, the task list region, the current work area and the input window are observed with colours that are not all the same, and the run reports which region it identified and which colour it observed for each of them.
- **AC-5**: Screen regions — the input window is observed enclosed by a border visible on the screen, and the run reports that border as observed.
- **AC-6**: Screen regions — when a region cannot be identified, when two regions share one colour, or when the input window has no border, the run reports that region step as failed and the run as a whole is red.
- **AC-7**: Earlier regressions — the run is red when the client repeats its status message while the state is unchanged on scrolling, on mouse selection or on resize; red when a selection is lost after release or after the pointer moves; and red when a typed character is not shown immediately.
- **AC-8**: Earlier regressions — a selection made over the startup identity block stays selected after release and after the pointer moves, a selection crossing a section border does the same, and the text the terminal copies in both cases is exactly the selected text.
- **AC-9**: Real evidence only — everything above is observed in the one existing real-terminal run of the installed client against the real engine in a single session, with no step satisfied by a stub, a fake screen, a recorded transcript or simulated input, and with every unexercisable step reported as red.

## Work Packages

### 1. Startup identity block on the first screen
- Startup identity — the client's real-terminal end-to-end run must assert, on the first screen of the freshly started installed client and before any keystroke, that the screen shows the product's text-art logo together with the engine version and the client's own version, and must report that assertion as its own named step whose evidence is the observed screen.
- Startup identity — the run must judge the logo as text art drawn over at least two consecutive non-blank rows, must accept any artwork the client draws, and must fail when the logo is absent or reduced to a single plain line of text.
- Startup identity — the run must obtain the engine version from the engine running in the same stack and the client version from the client installed for that same run, compare each with the value shown on the first screen, and be able to say which displayed value is the engine's and which is the client's; a displayed value that is missing, empty or different makes the step fail.
- Startup identity — starting the installed client in the run's real terminal and reading the screen back yields the product's text-art logo over at least two non-blank rows together with a clearly labelled engine version and client version, and the run reports this as a passing named step whose evidence is the observed screen.
- Startup identity — the engine version and the client version shown on that screen are identical to the versions the real engine and the installed client report in the same run.
- Startup identity — when the logo or either version is absent from the startup screen, the run reports that identity step as failed, never as skipped or absent, and the run as a whole is red.

### 2. Distinct region colours and the bounded input window
- Screen regions — the run must assert on the live screen of the running client that the current project region, the task list region, the current work area and the input window are displayed in colours that differ from one another, judged by what the terminal displays for those regions and never by a setting held inside the client.
- Screen regions — the run must assert that the input window is enclosed by a visible border drawn around it on the screen.
- Screen regions — the run must record, for each of the four regions, which region it identified and which colour it observed there, and must fail with the observed screen recorded when a region cannot be identified, when two regions show the same colour, or when the input window has no border.
- Screen regions — on the real terminal the current project region, the task list region, the current work area and the input window are observed with colours that are not all the same, and the run reports which region it identified and which colour it observed for each of them.
- Screen regions — the input window is observed enclosed by a border visible on the screen, and the run reports that border as observed.
- Screen regions — when a region cannot be identified, when two regions share one colour, or when the input window has no border, the run reports that region step as failed and the run as a whole is red.

### 3. Earlier terminal regressions stay covered
- Earlier regressions — the same run must still fail when the client prints its status message again while the state is unchanged, including on scrolling, on mouse selection and on window resize.
- Earlier regressions — the same run must still fail when a mouse selection vanishes after release or after the pointer moves, and the text the terminal copies must still be exactly the selected text; this coverage must now include a selection made over the startup identity block and a selection that crosses a section border.
- Earlier regressions — the same run must still fail when a typed character does not appear immediately.
- Earlier regressions — the run is red when the client repeats its status message while the state is unchanged on scrolling, on mouse selection or on resize; red when a selection is lost after release or after the pointer moves; and red when a typed character is not shown immediately.
- Earlier regressions — a selection made over the startup identity block stays selected after release and after the pointer moves, a selection crossing a section border does the same, and the text the terminal copies in both cases is exactly the selected text.

### 4. One real-terminal run with real evidence only
- Real evidence only — the identity and region assertions must be executed inside that one existing real-terminal run, against the installed client and the real engine in a single session, with no second surface, stub, fake screen, recorded transcript or simulated input standing in for any part of them; a step that cannot be exercised must make the run red rather than be skipped.
- Real evidence only — everything above is observed in the one existing real-terminal run of the installed client against the real engine in a single session, with no step satisfied by a stub, a fake screen, a recorded transcript or simulated input, and with every unexercisable step reported as red.

## Scope Boundaries

- Extend the client's existing real-terminal end-to-end run with named steps that assert the startup identity block: the logo, the engine version and the client's own version.
- Assert from the terminal's own rendering that the current project, the task list, the current work area and the input window are displayed in colours that differ from one another and that the input window is enclosed by a visible border.
- Record the observed startup screen, the displayed version values, the colour observed per region and the observed border as the evidence of those steps.
- Keep the existing failure conditions of that run in force: repeated status output while the state is unchanged, a selection that vanishes, and a keystroke that is not shown immediately.
- Extend the selection-and-copy coverage so a selection made over the startup identity block and a selection crossing a section border keep their selection and copy exactly the selected text.
- Report every step that cannot be exercised as a failure of the run, never as a skip or an absent step.
- Choosing, changing or reviewing the client's logo artwork, palette, wording or layout.
- Asserting the content of the compact work-state section, which belongs to its own task in the same release.
- Changing how the engine or the client reports its own version.
- Adding a second terminal run, a new harness or any new user surface for the client.
- Changing the client's scripted or non-interactive output.
- Changing engine behaviour, the engine's facts about tasks and projects, or any release version.
- Adding or requiring any automated check that reads a documentation file.

## Risks

- Reading colour back from a terminal can be unreliable; if the run can only see characters and not their attributes, the colour assertion can become a false pass or an intermittent failure.
- An identity block shown at first paint can be gone once later output is written, so the assertion can pass while the owner still sees a screen without its identity block.
- The extra steps lengthen an already long real-terminal run and can make it exceed its time budget, producing timeouts that read like behaviour failures.
- The version comparison breaks if either program formats the version it reports differently from the way the screen shows it, and the failure would then look like a missing version.
- If the client-side screen work is not present in the client the run drives, this task's run is red; that is a real gap in the release and must be reported, never weakened to make the run green.
- A colour-only separation is invisible on a terminal without colour support, so the run can pass on its own terminal while the owner's terminal still shows an undifferentiated screen.
- Adding assertions to an existing run can weaken the earlier conditions if a step ends up skipped or bypassed, letting a repeated status message, a lost selection or a delayed keystroke pass unnoticed.

## Open Questions

- None.

## Assumptions

- The client-side screen work — logo, both versions, region colours and the input border — is delivered by the client tasks of the same release; this task asserts it and does not implement it.
- The run drives the client built from the client repository's current work, so it sees the latest screen work rather than an older published copy.
- The terminal the run drives exposes per-region colour and the drawn border as things that can be read back from the displayed screen.
- Regions count as distinct when the terminal displays different attributes for them; identical attributes fail even if the client intended different colours.
- The client already labels its regions well enough that the run can identify which region is the current project, the task list, the current work and the input window from the screen itself.
- The logo artwork may change over time; the assertion is on text-art presence over several rows, not on exact glyphs.
- The engine already reports its own version to the client, so no engine change is needed for the identity assertion.
- A terminal without colour support is outside this task's judging scope; degradation there is covered by the client-side work and by review, not by this run.

## Related Documents

- docs/program/decisions.md
- docs/program/state.md
- tests/e2e/README.md
- environment.yaml

## Revision History

- 1.0.0 — Initial specification for the task asserting the startup identity block and the screen-region colours and input border in the client's real-terminal end-to-end run.
- 1.1.0 — Requirements and acceptance grouped into four cohesive work packages with integer indices; implementation detail removed from requirements, acceptance, constraints, goals, risks and assumptions.
- 1.2.0 — Each work package now carries its own title.
- 1.3.0 — Risk wording rephrased to remove the flagged implementation term; startup-block, weakened-check and version-format risks restated as observable outcomes.
