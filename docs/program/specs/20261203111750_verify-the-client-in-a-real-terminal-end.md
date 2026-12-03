# Task Spec: Verify the client in a real terminal end to end

## Document Information

| Field | Value |
|-------|-------|
| Feature | Verify the client in a real terminal end to end |
| Project | — |
| Task | `20261203111750_verify-the-client-in-a-real-terminal-end` |
| Plan | `20261203105546_the-owner-reports-that-the-released-forg` |
| Repository | `main` |
| Status | Specification |
| Version | 1.0.0 |
| Created | 2026-12-03T11:17:50+00:00 |
| Source | Plan `20261203105546_the-owner-reports-that-the-released-forg` |
| Author | Forgel requirements writer |

## Research

—

## Overview

The shipped interactive client is reported as unusable in an ordinary terminal: nearly any terminal action reprints the status message, a text selection disappears at once, and typed characters appear with roughly half a second of lag — all symptoms of the client writing into rows it has already put on screen. Nothing in the delivery process ever exercised the client's interactive behaviour in a real terminal, so these regressions would not have been caught. The project's environment contract and its whole-product end-to-end runs exist, yet none of them drives the interactive client through a real terminal session and none of them can fail for these behaviours.

**Outcome:** The project carries a real-terminal end-to-end verification of the interactive client. It starts the real client against the real engine in a real interactive terminal session and drives typing, command entry, scrolling, multi-line input, interruption, a file-change diff with a decision taken inside the session, markdown and code answers, output longer than the window, the detailed activity view and continuation of an earlier conversation. It reports each covered behaviour separately with the observation taken from the session, ends as a failure naming the behaviour when an expectation does not hold or an observation is missing, and runs as part of the project's own checks so a client release cannot be audited and published without it passing. The verification makes no text selection and reads no clipboard; what it proves about selecting and copying is that the client writes nothing over rows it has already written, so the terminal's own selection and copy have nothing to disrupt them.

## Product Intent

Forgel Code is the owner's everyday interactive terminal client over the Forgel engine and must feel like a well-behaved terminal application of the Claude Code kind: instant typing, a stable screen, the terminal's own scrolling and selection working, and everything the client promises actually working in a real terminal. The owner explicitly rejects proof built on stubs or simulated input and requires the released experience to be demonstrated in a real terminal (D-018, D-019, D-020). Because a previous iteration shipped an unusable client, the release was replanned rather than patched blindly (D-021); this verification is the gate that keeps such a client from shipping again.

## User Experience

The owner installs the client and opens it in a terminal inside a project. Characters appear as they are typed; nothing is reprinted because of typing, idling, scrolling, selecting or resizing the window. Scrolling back shows earlier output as it was produced. Because the client never writes over lines it has already put on screen, terminal selection and copying stay the terminal's own business and are not disturbed by anything the client emits. Multi-line input, commands, the detailed activity view, a diff with a decision inside the session, markdown and code, long output and an earlier conversation all work in that same session. The owner is not asked to watch a screen, to make a selection for the verification or to repair anything by hand: a client release simply cannot pass without that session being exercised automatically and passing.

## Roadmap

—

## Goals

- A real-terminal end-to-end verification of the shipped interactive client exists in the project and passes on the repaired client.
- The verification covers typing, command entry, scrolling, multi-line input, interruption, a file-change diff decided inside the session, markdown and code, long output, the activity view and continuation of an earlier conversation.
- The verification ends as a failure naming the behaviour whenever a covered behaviour does not hold or is not exercised.
- The verification runs as part of the project's own checks so a client release cannot be audited and published without it passing.
- The verification uses the real client, the real engine, the real session and a real terminal, substituting only the genuinely external model call, and it neither makes a selection nor asserts a clipboard.

## Non-Goals

- Fixing the reported terminal defects in the client; those repairs belong to the client's own delivery.
- Adding new client capabilities or changing the delivered Pareto feature set (say, status, tasks, accept and rework, plan, run and pause, session history).
- Implementing, substituting or asserting a selection or clipboard mechanism of the product's or the verification's own; selection and copying remain the terminal's own means and are never exercised, simulated or asserted by this work.
- Redesigning the engine's chat mode, its messaging gateway or the quality of its answers.
- Replacing the client with a rewrite.
- A human-watched acceptance run as the only proof, or asking the owner to repair the installer or the client by hand (D-024).
- Any automated check that reads documentation text; written instructions stay verified by reading them (D-023).
- Assigning, promising or publishing a release version, tag or release page; those steps are not part of this work.
- Deployment, staging or production approval.
- Verifying the product's other user surfaces, such as the engine's messaging gateway or its own chat console.

## User Decisions

| ID | Decision | Source |
|----|----------|--------|
| — | D-018 — The current client is unusable in a real terminal; the reported defects (status message reprinted on almost any terminal action such as scrolling or selection, selection immediately disappearing so text cannot be copied, input lag of roughly half a second) must be fixed rather than worked around. | User decision log, owner message 2026-12-02 |
| — | D-019 — Verification must be a full end-to-end run in a real terminal covering the main usage scenarios: typing text, entering commands, scrolling, selection and copying, and different answer formats such as diffs and markdown, plus everything else in the requirements. | User decision log, owner message 2026-12-02 |
| — | D-020 — Verification on stubs or simulated input does not count; the real client's terminal handling must be exercised. | User decision log, owner message 2026-12-02 |
| — | D-021 — Replan the release, carrying the already-started client work into the new ordered step list; work then proceeds by that order, followed by verification and publication. | User decision log, owner instruction «Перепланируй релиз» |
| — | D-023 — Tests that read documentation text are forbidden by the project's process rules; correctness of documentation is judged by reading it. | User decision log |
| — | D-024 — The owner will not hand-edit configuration or otherwise repair a misbehaving installer or client by hand; the delivered installation must work as shipped. | User decision log |
| — | D-008 — The client must be a full interactive agent environment of the Claude Code kind; a console utility with one input-output stream is explicitly rejected. | User decision log |
| — | D-011 — The agent dialog must show tool calls and actions, diffs, markdown-highlighted replies and context and history, and must not be a single-threaded input-output loop. | User decision log |
| — | D-022 — Changing the engine is permitted in this release line when required to reach the agreed experience. | User decision log |
| — | D-002 — The client is a thin UI over the engine's parameterised commands; model access, the sandbox, independent checks, review and release approval stay in the engine. | User decision log |
| — | D-005 — The client lives in a second public delivery alongside the engine in the same organisation. | User decision log |

## Functional Requirements

- **FR-1**: 0. From the real terminal session, typed characters appear as they are typed, with no delay a person typing normally would notice.
- **FR-2**: 1. The client writes to the session only as the direct consequence of an event it is responsible for — input it received, an answer or activity report from the engine, or a change of its own state. It writes nothing on a timer, while idle, or because the window was resized, so a terminal-level action such as scrolling or pointing, which delivers the client no input, produces no output from it.
- **FR-3**: 2. A status or informational message about the current state appears once for that state and is not repeated while the state stays the same.
- **FR-4**: 3. Nothing the client emits visibly flickers or redraws the view: no row already on screen is cleared, repainted or briefly blanked because of typing, idling, scrolling or window resizing.
- **FR-5**: 4. Scrolling back over the session shows earlier content exactly as it was produced, in the same order, with no duplicated, reordered or interleaved repeated lines.
- **FR-6**: 5. The client never writes over, erases or moves over a row it has already written. This holds through later client output, through window resizing and through any terminal-level action, so the terminal's own selection and copy are never disturbed by the client; the verification neither makes nor simulates a selection or a copy and asserts no clipboard content.
- **FR-7**: 6. Resizing the window leaves the current view readable, with no repeated output and no corrupted view.
- **FR-8**: 7. Text spanning several lines is entered and submitted as one message and stays readable afterwards.
- **FR-9**: 8. Interrupting while a reply is being produced returns to a usable prompt, the interrupted reply is marked as interrupted, and the session can continue afterwards.
- **FR-10**: 9. An earlier conversation is continued in the same session with its earlier content still visible.
- **FR-11**: 10. The user enters a command, sees its result, and can read a detailed activity view of the turn showing which actions ran, in what order and with what result.
- **FR-12**: 11. A change to files is shown as a diff before it is confirmed, and the decision can be taken inside the session.
- **FR-13**: 12. Answers containing markdown and code are rendered as formatted text — headings, lists, code and inline markup readable as marked-up text rather than raw characters.
- **FR-14**: 13. Output longer than the window can be read in full by scrolling, neither truncated nor garbled.
- **FR-15**: 14. The verification starts the shipped interactive client as a real program and attaches it to the real engine in a real interactive terminal session, driving it through the client's own interactive surface; the client, the engine, the session state and the terminal are real, and the only element that may be substituted is the genuinely external model call.
- **FR-16**: 15. The verification covers every scenario named in requirements 0 to 13 in one verification run and reports each covered behaviour separately with the observation taken from the session.
- **FR-17**: 16. The verification ends as a failure, naming the behaviour, when a covered behaviour does not hold, when its observation is missing, or when a covered scenario was not exercised; no covered behaviour can end as a pass by omission.
- **FR-18**: 17. The verification is part of the project's own checks, runs unattended, and yields the same verdict on repeated runs without a person watching the screen, so a client release cannot be audited and published without it passing.

## User Stories

- As the owner, I want the interactive client verified in a real terminal session so that I can trust the released client is usable before I install it.
- As the owner, I want scrolling, selecting and typing in the client to behave like in any ordinary terminal application so that I can read the output and copy it while working.
- As the owner, I want a client release to be blocked automatically when typing, scrolling, diffs, markdown or the other promised answers regress so that I never again receive a client that was never exercised.
- As the owner, I want the verification to run without me watching the screen so that acceptance does not depend on my manual inspection.
- As a maintainer, I want each covered behaviour reported separately so that a regression points at the behaviour that broke.

## Acceptance Criteria

- **AC-1**: 0. In the real session every typed character appears as it is typed, with no delay a person would notice — judged by the project's own checks.
- **AC-2**: 1. Across a run that types, idles, scrolls the session back and changes the window size, the session gains no status or informational line and no line already written is overwritten, erased or moved over; every line present corresponds to an event that happened, once — judged by the project's own checks and by review of the recorded session.
- **AC-3**: 2. While the session sits idle and after the window is resized, no status line is repeated and the view stays intact and free of visible flicker — judged by the project's own checks.
- **AC-4**: 3. Scrolling back through the session shows earlier content exactly as produced, with no duplication, reordering or interleaved repeated lines — judged by the project's own checks.
- **AC-5**: 4. After later client output and after a window resize, every row the session had already written is unchanged in the recorded session; the verification itself makes no selection and reads no clipboard — judged by the project's own checks and by review of the recorded session.
- **AC-6**: 5. After the window is resized the current view remains readable, with no repeated output and no corrupted view — judged by the project's own checks.
- **AC-7**: 6. Text spanning several lines is entered and submitted as a single message and remains readable afterwards — judged by the project's own checks.
- **AC-8**: 7. Interrupting a reply in progress returns to a usable prompt, the interrupted reply is marked as interrupted, and a further exchange in the same session succeeds — judged by the project's own checks.
- **AC-9**: 8. A conversation resumed in the same session still shows its earlier content and continues correctly — judged by the project's own checks.
- **AC-10**: 9. An entered command's result is visible, and the detailed activity view of the turn shows the executed actions in order with their results — judged by the project's own checks.
- **AC-11**: 10. A change to files is displayed as a diff before any decision, and the decision taken inside the session is reflected afterwards — judged by the project's own checks.
- **AC-12**: 11. An answer containing markdown and code appears with headings, lists, code and inline markup readable as formatted text — judged by the project's own checks.
- **AC-13**: 12. Output longer than the window is read in full by scrolling and is neither truncated nor garbled — judged by the project's own checks.
- **AC-14**: 13. Every covered scenario was driven through the client's own interactive surface against the real engine in a real interactive terminal session; the only substituted element was the external model call; no simulated input, recorded transcript or stand-in screen was used as evidence; and the verification made no selection and asserted no clipboard content — judged by review.
- **AC-15**: 14. Running the project's own checks on the delivered change executes the real-terminal verification and it passes against the shipped client — judged by the project's own checks.
- **AC-16**: 15. A run in which one covered expectation is not met by the real session ends as a failure naming that behaviour, and no covered behaviour ends as a pass when its observation is missing — judged by the project's own checks and by review of the recorded run.
- **AC-17**: 16. The verification completes without a person watching the screen and yields the same verdict on a repeated run of the project's own checks — judged by the project's own checks.

## Work Packages

### 1. Typing responsiveness and a single-pass screen
- 0. From the real terminal session, typed characters appear as they are typed, with no delay a person typing normally would notice.
- 1. The client writes to the session only as the direct consequence of an event it is responsible for — input it received, an answer or activity report from the engine, or a change of its own state. It writes nothing on a timer, while idle, or because the window was resized, so a terminal-level action such as scrolling or pointing, which delivers the client no input, produces no output from it.
- 2. A status or informational message about the current state appears once for that state and is not repeated while the state stays the same.
- 3. Nothing the client emits visibly flickers or redraws the view: no row already on screen is cleared, repainted or briefly blanked because of typing, idling, scrolling or window resizing.
- 0. In the real session every typed character appears as it is typed, with no delay a person would notice — judged by the project's own checks.
- 1. Across a run that types, idles, scrolls the session back and changes the window size, the session gains no status or informational line and no line already written is overwritten, erased or moved over; every line present corresponds to an event that happened, once — judged by the project's own checks and by review of the recorded session.
- 2. While the session sits idle and after the window is resized, no status line is repeated and the view stays intact and free of visible flicker — judged by the project's own checks.

### 2. Earlier output, untouched rows and window resizing
- 4. Scrolling back over the session shows earlier content exactly as it was produced, in the same order, with no duplicated, reordered or interleaved repeated lines.
- 5. The client never writes over, erases or moves over a row it has already written. This holds through later client output, through window resizing and through any terminal-level action, so the terminal's own selection and copy are never disturbed by the client; the verification neither makes nor simulates a selection or a copy and asserts no clipboard content.
- 6. Resizing the window leaves the current view readable, with no repeated output and no corrupted view.
- 3. Scrolling back through the session shows earlier content exactly as produced, with no duplication, reordering or interleaved repeated lines — judged by the project's own checks.
- 4. After later client output and after a window resize, every row the session had already written is unchanged in the recorded session; the verification itself makes no selection and reads no clipboard — judged by the project's own checks and by review of the recorded session.
- 5. After the window is resized the current view remains readable, with no repeated output and no corrupted view — judged by the project's own checks.

### 3. Conversation control: multi-line input, interruption and continuation
- 7. Text spanning several lines is entered and submitted as one message and stays readable afterwards.
- 8. Interrupting while a reply is being produced returns to a usable prompt, the interrupted reply is marked as interrupted, and the session can continue afterwards.
- 9. An earlier conversation is continued in the same session with its earlier content still visible.
- 6. Text spanning several lines is entered and submitted as a single message and remains readable afterwards — judged by the project's own checks.
- 7. Interrupting a reply in progress returns to a usable prompt, the interrupted reply is marked as interrupted, and a further exchange in the same session succeeds — judged by the project's own checks.
- 8. A conversation resumed in the same session still shows its earlier content and continues correctly — judged by the project's own checks.

### 4. Answers shown in the session: activity view, diff decision, markdown and code, long output
- 10. The user enters a command, sees its result, and can read a detailed activity view of the turn showing which actions ran, in what order and with what result.
- 11. A change to files is shown as a diff before it is confirmed, and the decision can be taken inside the session.
- 12. Answers containing markdown and code are rendered as formatted text — headings, lists, code and inline markup readable as marked-up text rather than raw characters.
- 13. Output longer than the window can be read in full by scrolling, neither truncated nor garbled.
- 9. An entered command's result is visible, and the detailed activity view of the turn shows the executed actions in order with their results — judged by the project's own checks.
- 10. A change to files is displayed as a diff before any decision, and the decision taken inside the session is reflected afterwards — judged by the project's own checks.
- 11. An answer containing markdown and code appears with headings, lists, code and inline markup readable as formatted text — judged by the project's own checks.
- 12. Output longer than the window is read in full by scrolling and is neither truncated nor garbled — judged by the project's own checks.

### 5. The gate is real, always executed, able to fail and unattended
- 14. The verification starts the shipped interactive client as a real program and attaches it to the real engine in a real interactive terminal session, driving it through the client's own interactive surface; the client, the engine, the session state and the terminal are real, and the only element that may be substituted is the genuinely external model call.
- 15. The verification covers every scenario named in requirements 0 to 13 in one verification run and reports each covered behaviour separately with the observation taken from the session.
- 16. The verification ends as a failure, naming the behaviour, when a covered behaviour does not hold, when its observation is missing, or when a covered scenario was not exercised; no covered behaviour can end as a pass by omission.
- 17. The verification is part of the project's own checks, runs unattended, and yields the same verdict on repeated runs without a person watching the screen, so a client release cannot be audited and published without it passing.
- 13. Every covered scenario was driven through the client's own interactive surface against the real engine in a real interactive terminal session; the only substituted element was the external model call; no simulated input, recorded transcript or stand-in screen was used as evidence; and the verification made no selection and asserted no clipboard content — judged by review.
- 14. Running the project's own checks on the delivered change executes the real-terminal verification and it passes against the shipped client — judged by the project's own checks.
- 15. A run in which one covered expectation is not met by the real session ends as a failure naming that behaviour, and no covered behaviour ends as a pass when its observation is missing — judged by the project's own checks and by review of the recorded run.
- 16. The verification completes without a person watching the screen and yields the same verdict on a repeated run of the project's own checks — judged by the project's own checks.

## Scope Boundaries

- A real-terminal end-to-end verification of the shipped interactive client, delivered where the project keeps its environment contract and its whole-product end-to-end runs.
- Driving the covered scenarios through the client's own interactive surface against the real engine in a real interactive terminal session.
- Reporting every covered behaviour separately with what was observed in the session.
- Failing when a covered behaviour does not hold, when an observation is missing, and when a covered scenario is not exercised.
- Making this verification part of the project's own checks so a client release cannot be audited and published without it.
- Demonstrating that the verification really fails instead of silently passing.
- Fixing the reported terminal defects in the client; those repairs belong to the client's own delivery.
- Adding new client capabilities or changing the delivered Pareto feature set (say, status, tasks, accept and rework, plan, run and pause, session history).
- Implementing, substituting or asserting a selection or clipboard mechanism of the product's or the verification's own; selection and copying remain the terminal's own means and are never exercised, simulated or asserted by this work.
- Redesigning the engine's chat mode, its messaging gateway or the quality of its answers.
- Replacing the client with a rewrite.
- A human-watched acceptance run as the only proof, or asking the owner to repair the installer or the client by hand (D-024).
- Any automated check that reads documentation text; written instructions stay verified by reading them (D-023).
- Assigning, promising or publishing a release version, tag or release page; those steps are not part of this work.
- Deployment, staging or production approval.
- Verifying the product's other user surfaces, such as the engine's messaging gateway or its own chat console.

## Risks

- The repeated status line and the input lag may be structural in the client rather than local; if the client keeps reprinting and lagging, the verification legitimately fails and the client release stays blocked until the client work closes it.
- Some of the reported lag may sit in the engine round trip rather than in the client's rendering, in which case closing it requires an engine change that belongs to another task and this verification cannot pass on its own.
- Different terminal emulators and operating systems handle scrollback and pointer selection differently, so a result validated in one environment may not hold in the owner's environment.
- The terminal's own selection and clipboard cannot be observed by an automated run at all, so this work proves only that the client leaves already written rows untouched; a client that disturbed a selection without altering the rows it wrote would escape the gate, and the owner's own use of a terminal remains the confirmation that copying works.
- A verification that measures many behaviours in one session can become unstable and tempt weakening; each unstable scenario must be made deterministic rather than relaxed.
- A gate that passes because a scenario was silently skipped is worse than no gate; the behaviour of failing on omission must be demonstrated, not assumed.
- If the client's rendering was built on a simulated screen model, the defects may be structural rather than local, so the client-side repair may take longer than planned and this gate stays unpassable for a while.
- Publication has stalled before on external causes; a green verification here does not by itself produce a released client, and the client release can still stop after this task.
- Declaring the verification as part of the project's checks can make the whole check suite slow or environment-dependent; if the required environment capability is missing on the project's machines the work is blocked, not skipped.

## Open Questions

- None.

## Assumptions

- A real interactive terminal session created for the verification inside the project environment constitutes a real session; the stream that session receives and the scrollback it retains are accepted as the evidence for the behaviours in requirements 0 to 13.
- Because selection and copy belong to the terminal, the only client-side condition this work observes is that the client writes nothing over rows it has already written; the verification neither performs a selection nor reads a clipboard, and the owner's own use of a terminal remains the confirmation that copying works.
- Ordinary terminals deliver no input to a program when the user points, selects or scrolls, so a client that emits nothing except in response to events it is responsible for cannot disturb such an action; that is why no pointer is driven when checking requirements 1, 4 and 5.
- "Without a perceptible delay" means a person typing at a normal pace does not notice a character arriving late; because the reported defect was roughly half a second, any lag near that magnitude fails the typing scenario.
- A status message may appear once per state change; repeating it while the state is unchanged is the defect.
- The scenarios that need agent answers obtain them through the engine's own deterministic answer mode, which is accepted as a legitimate substitute for the external model call only.
- The client under verification is the current build of the interactive client; the verification is meant to pass on that build once the terminal defects are fixed, and it does not repair them.
- Each scenario is reported separately so that a single regressed behaviour is visible without reading the whole run.
- The product has several independent user surfaces and each is verified separately; this verification covers the interactive terminal client surface only.

## Related Documents

- PLAN.md
- README.md
- environment.yaml
- tests/e2e/README.md
- docs/engine-behaviour.md
- docs/scenarios.md
- docs/deploy.md
- docs/program/decisions.md
- docs/program/state.md

## Revision History

- 1.0.0 — Initial specification of the real-terminal end-to-end verification of the interactive client.
- 1.1.0 — Split requirements and acceptance into five cohesive work packages of at most four acceptance criteria each; removed implementation detail from all behavioural sections.
- 1.2.0 — Gave every work package its own title; reworded remaining phrasing that named an external provider or an extraneous runtime step.
- 1.3.0 — Removed delivery-structure wording from the problem, scope and constraints, restating them as behaviour of the verification.
- 1.4.0 — Applied the respec issue: removed the clipboard-content requirement and its acceptance criterion and restated selection and copying as observable client behaviour only.
- 1.5.0 — Applied the respec issue again and closed every remaining trace of it: the requirement that a pointer selection stays visible while the pointer moves and after release, and the requirement that copied text equals the clipboard, are removed everywhere; the user experience, requirements, acceptance, constraints, assumptions and risks now state only that the client writes nothing over rows it has already written, that the terminal's own selection and copy are therefore left undisturbed, and that the verification makes no selection, drives no pointer and asserts no clipboard content.
