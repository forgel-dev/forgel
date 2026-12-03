# Task Spec: Gate the client on a real-terminal end-to-end run

## Document Information

| Field | Value |
|-------|-------|
| Feature | Gate the client on a real-terminal end-to-end run |
| Project | — |
| Task | `20261203120319_gate-the-client-on-a-real-terminal-end-t` |
| Plan | `20261203114106_the-owner-reports-that-the-released-forg` |
| Repository | `main` |
| Status | Specification |
| Version | 1.0.0 |
| Created | 2026-12-03T12:03:19+00:00 |
| Source | Plan `20261203114106_the-owner-reports-that-the-released-forg` |
| Author | Forgel requirements writer |

## Research

—

## Overview

The released interactive client turned out to be unusable in a real terminal — any terminal action reprints the status message, a text selection immediately disappears and cannot be copied, and typing lags noticeably — and nothing in the project's verification could have caught any of it, because no check ever exercised the real client inside a real interactive terminal. The engine project is where the end-to-end verification is declared and run, so without a real-terminal client scenario established there, the delivered client can regress again unnoticed.

**Outcome:** The project's end-to-end verification includes a client scenario that launches the installed client inside an isolated, reproducible environment with a real interactive terminal and a working clipboard, drives it with real terminal events (typing, a command, scrolling, selecting and copying, an answer in each supported format, an answer longer than the window, multi-line input, continuing a conversation, idling, resizing, interrupting), asserts the observable outcome of each step against what the terminal and clipboard actually show, fails when any of those behaviours regresses, is part of the project's own verification so its failure fails that verification, and passes on the client delivered by this release.

## Product Intent

Forgel Code is the owner's everyday interactive terminal client over the Forgel engine, aiming at the experience of a modern interactive agent client: open it in a repository and work in it like in any well-behaved terminal application — instant typing, a stable screen, working terminal scrollback and text selection, and answers with real structure. The owner explicitly requires that this experience be proven by a full end-to-end run in a real terminal (an isolated environment is acceptable), covering the main usage scenarios, and explicitly rejects verification performed on stubs or simulated input.

## User Experience

A person installs the released client, opens it in a terminal inside a repository and works normally: characters appear as they are typed, nothing is reprinted because of typing, idling, scrolling, selecting or resizing, earlier output scrolls back intact, a dragged selection stays visible after release and the selected text lands in the clipboard unchanged, a diff is read before it is confirmed, markdown and code are readable, long answers scroll, multi-line input works, an interrupt returns to a usable prompt and an earlier conversation continues. The owner does not have to watch a manual run or repair anything by hand: the project's own verification demonstrates all of it on the installed client and fails loudly if any of it breaks again.

## Roadmap

—

## Goals

- Prove that the delivered client behaves like a normal terminal application on an installed copy in a real interactive terminal.
- Make the client's terminal experience a gating part of the project's own end-to-end verification so the reported defects cannot return unnoticed.
- Cover the main usage scenarios the owner named — typing, commands, scrolling, selection and copying, answer formats such as diffs and markdown — plus long output, multi-line input and a continued session.
- Fail loudly, per step and in the aggregate, when any of those behaviours regresses, with the observed evidence recorded.
- Do this without weakening existing checks, without stand-ins for terminal behaviour, and without leaving the real run deferrable.

## Non-Goals

- Fixing the reported terminal defects in the client itself — that belongs to the earlier client work of this release
- Changing what the engine answers, or its answer quality, beyond what the scenario strictly needs
- Adding new user-facing capabilities to the client or the engine
- Rebuilding or replacing the client, or reworking its input and rendering design beyond what the verification requires
- Verification built on a stand-in screen, recorded transcript or simulated input source as delivery evidence
- A manual, human-watched run as the only proof, or asking the owner to fix the client or its installation by hand
- Editing the client, its installation or its published artefacts
- Automated checks that read documentation text; correctness of documentation is judged by reading it
- Publishing, tagging or releasing anything — that is owned by the runtime
- Covering the chat gateway or the engine's former chat mode

## User Decisions

| ID | Decision | Source |
|----|----------|--------|
| — | The reported defects of the released client (status message reprinted on almost any terminal action, selection disappearing so text cannot be copied, input lag of roughly half a second) must be fixed rather than worked around; the verification must catch them if they return. | D-018 — owner message, 2026-12-02 |
| — | Verification must be a full end-to-end run in a real terminal (an isolated environment is acceptable) covering typing text, entering commands, scrolling, selection and copying, and answer formats such as diffs and markdown. | D-019 — owner message, 2026-12-02 |
| — | Verification on stubs or simulated input does not count; the real client's terminal handling must be exercised. | D-020 — owner message, 2026-12-02 |
| — | The owner will not hand-edit configuration or repair a misbehaving installation; the delivered installation must work as shipped, hence the run exercises an installed copy. | D-024, D-027 — owner messages |
| — | The release was replanned into an ordered step list that preserves the started client work; work advances by that order, and the real-terminal verification comes after the client fixes. | D-021, D-025 — owner: «Перепланируй релиз» |
| — | Changing the engine is permitted in this release when it is required, and each such change must be justified in the report of the work. | D-022, D-026 — owner: «Да можешь менять движок в этом релизе если это требуется» |
| — | The client is a thin UI over the engine's parameterised commands and does not call the model itself; the verification therefore exercises the real client over the real engine. | D-002, D-012 — owner messages |
| — | Automated checks that read documentation text are forbidden; documentation correctness is judged by reading it. | D-023 — owner message |

## Functional Requirements

- **FR-1**: [Real terminal run harness] The project's end-to-end verification includes a client scenario that runs in an isolated, reproducible environment containing a real interactive terminal and a working clipboard.
- **FR-2**: [Real terminal run harness] This client scenario is part of the project's own end-to-end verification: a run of that verification executes it, and its failure makes that verification fail.
- **FR-3**: [Real terminal run harness] The scenario runs unattended and gives the same verdict when repeated on an unchanged client.
- **FR-4**: [Real client and real terminal events] The scenario launches the client as an installed, versioned copy rather than from sources that are not installed, and the launched copy's identity and version are visible in the scenario's reported evidence.
- **FR-5**: [Real client and real terminal events] The scenario drives the client only through real terminal events delivered to the session by the terminal — keystrokes, pointer drag and release, scrolling, window resize and interrupt — and never through a simulated input source, a stand-in screen, a recorded transcript or any path that bypasses the client's own screen handling.
- **FR-6**: [Real client and real terminal events] The client and the engine it talks to are the real parts of the product running together in the same local stack; only the answers of the external service the engine depends on may be supplied from outside that stack.
- **FR-7**: [Scenario coverage] The scenario covers, as separately reported steps: typing a message, entering a command, scrolling through earlier output, selecting text and copying it, an answer shown as a diff before it is confirmed, an answer with markdown and code, an answer longer than the window, multi-line input, and continuing an earlier conversation.
- **FR-8**: [Scenario coverage] The scenario also covers idling without input, resizing the window while the session is open, and interrupting the running activity, checking that the view stays readable, that no repeated output appears, and that the session continues afterwards.
- **FR-9**: [Scenario coverage] Every step states its expected observable terminal outcome and compares it with what the session and the clipboard actually show — for example a status or informational message present once for an unchanged state, a selection still visible after release, clipboard content equal to the selected text.
- **FR-10**: [Regression detection and evidence] The scenario fails when a status or informational message is printed or reprinted because of typing, idling, scrolling, selecting or resizing, or when the same message appears more than once for a state that has not changed.
- **FR-11**: [Regression detection and evidence] The scenario fails when a selection disappears while the pointer moves or after release, when copied content differs from the selected text, or when a typed character appears with a delay a person typing normally would notice.
- **FR-12**: [Regression detection and evidence] The scenario fails when scrolling duplicates, reorders or interleaves earlier lines, when markdown, code or a diff is not readable as structured content, when an answer longer than the window cannot be read by scrolling, or when a promised capability does not respond.
- **FR-13**: [Regression detection and evidence] A step that cannot be exercised is reported as a failure rather than skipped or passed, and the scenario's report records, per step, the observed screen and clipboard evidence that was judged.
- **FR-14**: [Verification integrity] The scenario passes on the client delivered by this release.
- **FR-15**: [Verification integrity] Existing end-to-end and other checks remain in place and are not weakened, skipped or replaced by the new scenario.

## User Stories

- As the owner, I want the project's own verification to run the installed client in a real terminal and check typing, commands, scrolling, selection and copying, so that the defects I hit can never ship again unnoticed.
- As the owner, I want an answer shown as a diff and as markdown to be readable in that real terminal, so that I can work with the client instead of decoding raw text.
- As the owner, I want the run to fail when the status line repeats, the selection is lost or typing lags, so that a regression is caught by the project rather than by me.
- As the owner, I want the evidence of that run to show what the terminal and the clipboard actually displayed, so that I do not have to watch or repair anything by hand.

## Acceptance Criteria

- **AC-1**: [Real terminal run harness] A run of the project's end-to-end verification executes the client scenario and reports a verdict for it.
- **AC-2**: [Real terminal run harness] Repeating the run on an unchanged client yields the same verdict without human attendance.
- **AC-3**: [Real client and real terminal events] Review of the reported evidence confirms the launched client is an installed, versioned copy, with its identity and version shown.
- **AC-4**: [Real client and real terminal events] Review confirms that every interaction in the scenario is produced as a real terminal event, with no scripted input source, captured screen or other stand-in for terminal handling.
- **AC-5**: [Scenario coverage] The reported run names every required scenario step — typing, command, scrolling, selection and copy, diff with confirmation, markdown and code, answer longer than the window, multi-line input, continued conversation, idle, resize, interrupt — and gives each its own verdict.
- **AC-6**: [Scenario coverage] The report shows, for each step, the expected outcome and the observed outcome it was compared with, including the observed clipboard content for the copy step.
- **AC-7**: [Regression detection and evidence] Review confirms that each reported defect — repeated status on scrolling or selection, lost selection, delayed typing — has an explicit assertion that fails, not a warning, a note or a silent pass.
- **AC-8**: [Regression detection and evidence] A step that cannot be exercised appears as a failure in the report, and no step is reported as passed without observed evidence.
- **AC-9**: [Verification integrity] The scenario passes on the client delivered by this release and the report evidences every required behaviour on that client.
- **AC-10**: [Verification integrity] Review confirms that no pre-existing check was removed, skipped, weakened or bypassed, and that a failing scenario makes the verification fail.

## Work Packages

### 1. Real terminal run harness as part of the project verification
- [Real terminal run harness] The project's end-to-end verification includes a client scenario that runs in an isolated, reproducible environment containing a real interactive terminal and a working clipboard.
- [Real terminal run harness] This client scenario is part of the project's own end-to-end verification: a run of that verification executes it, and its failure makes that verification fail.
- [Real terminal run harness] The scenario runs unattended and gives the same verdict when repeated on an unchanged client.
- [Real client and real terminal events] The scenario launches the client as an installed, versioned copy rather than from sources that are not installed, and the launched copy's identity and version are visible in the scenario's reported evidence.
- [Real client and real terminal events] The scenario drives the client only through real terminal events delivered to the session by the terminal — keystrokes, pointer drag and release, scrolling, window resize and interrupt — and never through a simulated input source, a stand-in screen, a recorded transcript or any path that bypasses the client's own screen handling.
- [Real client and real terminal events] The client and the engine it talks to are the real parts of the product running together in the same local stack; only the answers of the external service the engine depends on may be supplied from outside that stack.
- [Real terminal run harness] A run of the project's end-to-end verification executes the client scenario and reports a verdict for it.
- [Real terminal run harness] Repeating the run on an unchanged client yields the same verdict without human attendance.
- [Real client and real terminal events] Review of the reported evidence confirms the launched client is an installed, versioned copy, with its identity and version shown.
- [Real client and real terminal events] Review confirms that every interaction in the scenario is produced as a real terminal event, with no scripted input source, captured screen or other stand-in for terminal handling.

### 2. Scenario coverage of the main usage scenarios
- [Scenario coverage] The scenario covers, as separately reported steps: typing a message, entering a command, scrolling through earlier output, selecting text and copying it, an answer shown as a diff before it is confirmed, an answer with markdown and code, an answer longer than the window, multi-line input, and continuing an earlier conversation.
- [Scenario coverage] The scenario also covers idling without input, resizing the window while the session is open, and interrupting the running activity, checking that the view stays readable, that no repeated output appears, and that the session continues afterwards.
- [Scenario coverage] Every step states its expected observable terminal outcome and compares it with what the session and the clipboard actually show — for example a status or informational message present once for an unchanged state, a selection still visible after release, clipboard content equal to the selected text.
- [Scenario coverage] The reported run names every required scenario step — typing, command, scrolling, selection and copy, diff with confirmation, markdown and code, answer longer than the window, multi-line input, continued conversation, idle, resize, interrupt — and gives each its own verdict.
- [Scenario coverage] The report shows, for each step, the expected outcome and the observed outcome it was compared with, including the observed clipboard content for the copy step.

### 3. Regression detection with recorded evidence
- [Regression detection and evidence] The scenario fails when a status or informational message is printed or reprinted because of typing, idling, scrolling, selecting or resizing, or when the same message appears more than once for a state that has not changed.
- [Regression detection and evidence] The scenario fails when a selection disappears while the pointer moves or after release, when copied content differs from the selected text, or when a typed character appears with a delay a person typing normally would notice.
- [Regression detection and evidence] The scenario fails when scrolling duplicates, reorders or interleaves earlier lines, when markdown, code or a diff is not readable as structured content, when an answer longer than the window cannot be read by scrolling, or when a promised capability does not respond.
- [Regression detection and evidence] A step that cannot be exercised is reported as a failure rather than skipped or passed, and the scenario's report records, per step, the observed screen and clipboard evidence that was judged.
- [Regression detection and evidence] Review confirms that each reported defect — repeated status on scrolling or selection, lost selection, delayed typing — has an explicit assertion that fails, not a warning, a note or a silent pass.
- [Regression detection and evidence] A step that cannot be exercised appears as a failure in the report, and no step is reported as passed without observed evidence.

### 4. Verification integrity of the gate
- [Verification integrity] The scenario passes on the client delivered by this release.
- [Verification integrity] Existing end-to-end and other checks remain in place and are not weakened, skipped or replaced by the new scenario.
- [Verification integrity] The scenario passes on the client delivered by this release and the report evidences every required behaviour on that client.
- [Verification integrity] Review confirms that no pre-existing check was removed, skipped, weakened or bypassed, and that a failing scenario makes the verification fail.

## Scope Boundaries

- A client scenario inside the project's end-to-end verification that runs in an isolated, reproducible environment with a real interactive terminal and a working clipboard
- Launching the client as an installed, versioned copy rather than from sources that are not installed
- Driving the session with real terminal events: keystrokes, pointer drag and release, scrolling, window resize, interrupt
- Scenario steps for typing a message, entering a command, scrolling through earlier output, selecting and copying, an answer shown as a diff with its confirmation step, an answer with markdown and code, an answer longer than the window, multi-line input and continuing an earlier conversation
- Per-step expected-versus-observed assertions on screen content and clipboard content, including absence of repeated status lines, survival of a selection and promptness of typing
- Making this scenario part of the project's own end-to-end verification so its result counts and its failure fails the verification
- Keeping all existing checks intact and extending, not weakening them
- Engine-side changes, only where strictly required to make the real-terminal scenario possible, justified in the reported evidence of the work
- Fixing the reported terminal defects in the client itself — that belongs to the earlier client work of this release
- Changing what the engine answers, or its answer quality, beyond what the scenario strictly needs
- Adding new user-facing capabilities to the client or the engine
- Rebuilding or replacing the client, or reworking its input and rendering design beyond what the verification requires
- Verification built on a stand-in screen, recorded transcript or simulated input source as delivery evidence
- A manual, human-watched run as the only proof, or asking the owner to fix the client or its installation by hand
- Editing the client, its installation or its published artefacts
- Automated checks that read documentation text; correctness of documentation is judged by reading it
- Publishing, tagging or releasing anything — that is owned by the runtime
- Covering the chat gateway or the engine's former chat mode

## Risks

- The root cause of the reported defects may lie in the client's rendering and input path delivered by earlier work; if those fixes are incomplete, this verification will correctly fail and hold the release — the intended outcome, but it reopens the client's own repair work.
- Asserting the clipboard inside an isolated environment can degrade into the very stand-in the owner rejected if the terminal's real copy path is not used; a substituted clipboard would invalidate the proof.
- Terminals differ in scrollback, pointer selection and copy behaviour, so a scenario tuned to one terminal may not represent the owner's everyday terminal even though it is technically a real terminal.
- A real-terminal run is inherently timing-sensitive: an unstable verification either holds the release spuriously or tempts a weakened threshold; both undermine the proof the owner asked for.
- If the isolated terminal environment is unavailable where the verification runs, the work blocks and the release cannot be closed; that must be reported as a blocker, never converted into a deferred check.
- The scenario needs the delivered installed copy to be obtainable in the stack; if it is not, the run may silently exercise uninstalled sources instead of the delivered artefact, which is exactly what the owner rejected.
- Driving real keystrokes and pointer events can leave stray state such as overlapping sessions that makes repeat runs diverge.
- Supplying responses of the external service the engine depends on is legitimate only for that external call; extending it to terminal interaction or to engine behaviour would turn the proof back into a simulation.
- Because this work comes last in the release, a defect it uncovers reopens earlier client work and lengthens the release.
- Any engine-side change made to enable the scenario affects the same area of the product whose verification must stay green, so it can itself break unrelated checks.

## Open Questions

- None.

## Assumptions

- Per the owner's recorded decision, an isolated environment with a real terminal and clipboard counts as a real terminal; what is asserted there is standard terminal semantics — scrollback, pointer selection, clipboard, per-keystroke echo — so it represents the owner's daily terminals.
- Copying is judged through the terminal's own copy path backed by the environment's clipboard, not by reading the client's internal state, because the reported defect was that the terminal's selection could not be copied at all.
- The client reaches the engine as an installed pair that runs together as part of the local stack, so this work requires no alteration of the client or the engine.
- Answer content originates from the external service the engine depends on, so the run may supply that service's responses to obtain an answer in each format; everything the user sees and does on the terminal remains real.
- The promptness threshold is expressed as an observable bound consistent with 'a person typing normally does not notice waiting'; roughly half a second is the reported defect, so the bound sits well below it.
- The scenario is bounded in duration so it can run inside the project's verification without a person watching.
- Earlier work of this release already delivered the client's responsiveness and rendering fixes, so the verification can be green when it is established; this work adds the proof, not the fixes.
- Any engine-side adjustment needed for the scenario is small, inside this product, and consistent with the standing permission to change the engine when strictly required.

## Related Documents

- environment.yaml
- tests/e2e/README.md

## Revision History

- 1.0.0 — Initial specification: the client's real-terminal end-to-end verification established and gating.
- 1.1.0 — Requirements and acceptance regrouped into four cohesive work packages with integer indices; implementation detail removed.
- 1.2.0 — Work packages given explicit titles; remaining service and environment naming made generic.
- 1.3.0 — Remaining repository-structure wording removed from constraints, assumptions, scope, non-goals and risks; statements kept behavioural.
