# Task Spec: Echo typed characters immediately

## Document Information

| Field | Value |
|-------|-------|
| Feature | Echo typed characters immediately |
| Project | — |
| Task | `20261203120319_echo-typed-characters-immediately` |
| Plan | `20261203114106_the-owner-reports-that-the-released-forg` |
| Repository | `code` |
| Status | Specification |
| Version | 1.0.0 |
| Created | 2026-12-03T12:03:19+00:00 |
| Source | Plan `20261203114106_the-owner-reports-that-the-released-forg` |
| Author | Forgel requirements writer |

## Research

—

## Overview

In the released Forgel Code client a typed character does not reach the screen until roughly half a second after the key is pressed. The client's own work between a keypress and the screen — the request it sends on the owner's behalf and the state it keeps reading back on its own — stands in front of the keyboard, so typing in the client does not behave like typing in any other terminal application. The owner reports this as part of why the released client cannot be used in practice.

**Outcome:** Typing in the interactive client behaves like typing in any other terminal application: each character appears as it is pressed, whatever else the client is doing and whether or not an answer is arriving; a sentence typed while the client is occupied arrives complete, in order and unchanged; and an idle client does nothing in the background, so pausing to think produces neither engine work nor surprise output. Everything the client already offered still works, and no existing check was weakened to obtain the speed.

## Product Intent

Forgel Code is the owner's everyday interactive terminal client over the Forgel engine, aiming at the experience of Claude Code rather than a console wrapper around line-based request and response. It must feel like a normal, responsive terminal application: keystrokes land instantly and the client does not spend the owner's idle time doing work that could not have changed anything.

## User Experience

The owner opens the client in a terminal inside a repository and starts typing. Characters show up the moment they are typed, even while the agent is producing a long answer or the engine is slow to respond. Moving the caret, deleting, recalling an earlier message and pasting all take effect on the visible text at once. When the owner pauses to think, nothing happens on screen and nothing is sent anywhere; when a sentence is submitted, the answer, the tool activity and the state it reports appear as before, and a change made elsewhere shows up with that next request. A sentence half written when an answer completes stays exactly as written, with the caret where it was, and can be sent afterwards. Nothing the client already offered is lost: multi-line input, history, pasting large blocks, continuing an earlier conversation and reading answers all still work.

## Roadmap

—

## Goals

- Each typed character appears as it is pressed, independent of the engine's answer time, of an arriving answer and of anything else the client reads.
- A sentence typed while the client is occupied arrives complete, in order and unchanged.
- An idle client does nothing in the background and shows nothing of its own.
- Nothing the client already offers is lost, and no existing check is weakened to obtain the responsiveness.

## Non-Goals

- No new client capabilities are added: the delivered feature set (proposing a task from a sentence, task and release state, accept and send back for rework, planning a milestone, run and pause, short session history) stays as it is.
- The repeated printing of the status message on scrolling or selection is not repaired here; that is a separate step of the same release.
- The loss of text selection and copying is not repaired here; that is a separate step of the same release.
- The real-terminal end-to-end verification driving the installed client in a real terminal session is not delivered by this task; it is a later step of the same release.
- Markdown, code and diff rendering in answers is not redesigned here.
- The engine's answers, its command surface and the Telegram gateway are unchanged.
- Invoking the client outside an interactive session keeps its current behaviour and is not redesigned here.
- No engine change is expected; this work belongs to the client alone.

## User Decisions

| ID | Decision | Source |
|----|----------|--------|
| — | D-008: Forgel Code must be a full interactive agent environment like Claude Code; the console utility with one input-output stream is explicitly rejected. | docs/program/decisions.md, D-008 (owner message) |
| — | D-009: The Pareto 20/80 requirement means a real slice of Claude Code functionality, not the roughly 1% delivered earlier. | docs/program/decisions.md, D-009 (owner message) |
| — | D-010: The client must provide non-linear I/O, keyboard handling such as arrows, unlimited input length and Markdown highlighting in answers. | docs/program/decisions.md, D-010 (owner message) |
| — | D-018: The released client is unusable in a real terminal; the reported defects — the status message reprinted on almost any terminal action, a selection that disappears so text cannot be copied, and input lag of roughly half a second — must be fixed rather than worked around. | docs/program/decisions.md, D-018 (owner message, 2026-12-02) |
| — | D-025: The release is replanned; the already-started client work is carried into the new plan, work proceeds by the replanned order, followed by verification, audit and publication of 0.5.0. | docs/program/decisions.md, D-025 (owner: «Перепланируй релиз») |
| — | D-002/D-012: The client is a thin UI over the engine; the engine keeps model access, the sandbox, checks and releases. | docs/program/decisions.md, D-002 and D-012 (owner messages) |
| — | D-026: Changing the engine is permitted in this release when required to reach the agreed terminal experience, and each such change must be justified. | docs/program/decisions.md, D-026 (owner message) |

## Functional Requirements

- **FR-1**: R1 Each character typed into the interactive session appears as part of the visible input at the moment it is pressed, with no perceptible delay and without waiting for anything else the client is doing.
- **FR-2**: R2 Characters typed while the client is waiting for an answer, or while an answer is arriving, are still shown as they are pressed, and the answer continues to arrive on screen by itself.
- **FR-3**: R3 Characters typed in quick succession appear in the order they were typed, and none is dropped, duplicated, held back behind another or reordered.
- **FR-4**: R4 Caret movement, deletion, history recall and pasting a block change the visible input immediately, on the same terms as typing a character.
- **FR-5**: R5 While the owner is idle and nothing about the session changes, the client performs no work for or against the engine and shows no output of its own.
- **FR-6**: R6 The answer, the tool activity and the task and release state that the owner's own request produced are still shown afterwards, and a state that changed elsewhere appears with the owner's next request.
- **FR-7**: R7 A sentence half written when an answer completes, a notice appears or the screen is redrawn stays exactly as written with its caret in place, and can be submitted afterwards unchanged.
- **FR-8**: R8 However long the engine takes to answer, and whether it answers, fails or is interrupted, typed characters keep appearing at typing speed, the typed input is not lost, the failure is stated, and the session remains usable afterwards.
- **FR-9**: R9 Multi-line entry, pasting a large block, input history, continuing an earlier conversation, and reading answers and tool activity keep working as they did before.
- **FR-10**: R10 Invoking the client outside an interactive session keeps its current behaviour and its current speed.

## User Stories

- As the owner, I want every character I type to appear the moment I press the key, so that writing in the client feels like writing in any other terminal application.
- As the owner, I want to keep writing a long thought while the agent is still answering, so that I am never waiting on the client to catch up with my keyboard.
- As the owner, I want an idle client to sit still and do nothing in the background, so that pausing to think costs nothing and produces no surprise output.
- As the owner, I want the client to keep everything it already did for me — multi-line input, history, pasting, continuing a conversation, reading answers — so that gaining speed does not cost me features.

## Acceptance Criteria

- **AC-1**: A1 Typing a sentence into the interactive session one character at a time shows every character at the moment it is pressed, with no perceptible gap; checked by the project's automated checks.
- **AC-2**: A2 With an answer outstanding and arriving, further characters are echoed at once, and the sentence finally submitted contains every character typed, in order; checked by the project's automated checks.
- **AC-3**: A3 Caret movement, deletion, history recall and pasting a block change the visible input straight away and independently of any answer outstanding; checked by the project's automated checks.
- **AC-4**: A4 Over a period in which the owner types nothing and nothing changes, the client asks the engine for nothing and produces no output of its own; checked by the project's automated checks.
- **AC-5**: A5 What the owner's request produced is still shown after it completes, and a state that changed in the meantime appears with the owner's next request; judged by review.
- **AC-6**: A6 A half-written sentence survives an arriving answer or notice unchanged, with its caret, and is submitted afterwards exactly as written; checked by the project's automated checks.
- **AC-7**: A7 An engine that answers very slowly, fails or is interrupted neither delays nor loses typed characters, states the failure, and leaves the session usable; checked by the project's automated checks.
- **AC-8**: A8 Multi-line entry, pasting a block, input history, continuing an earlier conversation, reading answers and tool activity, and invocation outside an interactive session all still behave as before; checked by the project's automated checks.
- **AC-9**: A9 Review confirms that no offered capability was dropped for speed, that the checks whose premise was the withdrawn idle behaviour were replaced by checks of the behaviour that replaced it, and that no other check was removed or weakened; judged by review.

## Work Packages

### 1. Typing that keeps up
- R1 Each character typed into the interactive session appears as part of the visible input at the moment it is pressed, with no perceptible delay and without waiting for anything else the client is doing.
- R2 Characters typed while the client is waiting for an answer, or while an answer is arriving, are still shown as they are pressed, and the answer continues to arrive on screen by itself.
- R3 Characters typed in quick succession appear in the order they were typed, and none is dropped, duplicated, held back behind another or reordered.
- R4 Caret movement, deletion, history recall and pasting a block change the visible input immediately, on the same terms as typing a character.
- A1 Typing a sentence into the interactive session one character at a time shows every character at the moment it is pressed, with no perceptible gap; checked by the project's automated checks.
- A2 With an answer outstanding and arriving, further characters are echoed at once, and the sentence finally submitted contains every character typed, in order; checked by the project's automated checks.
- A3 Caret movement, deletion, history recall and pasting a block change the visible input straight away and independently of any answer outstanding; checked by the project's automated checks.

### 2. An idle session stays quiet
- R5 While the owner is idle and nothing about the session changes, the client performs no work for or against the engine and shows no output of its own.
- R6 The answer, the tool activity and the task and release state that the owner's own request produced are still shown afterwards, and a state that changed elsewhere appears with the owner's next request.
- R7 A sentence half written when an answer completes, a notice appears or the screen is redrawn stays exactly as written with its caret in place, and can be submitted afterwards unchanged.
- A4 Over a period in which the owner types nothing and nothing changes, the client asks the engine for nothing and produces no output of its own; checked by the project's automated checks.
- A5 What the owner's request produced is still shown after it completes, and a state that changed in the meantime appears with the owner's next request; judged by review.
- A6 A half-written sentence survives an arriving answer or notice unchanged, with its caret, and is submitted afterwards exactly as written; checked by the project's automated checks.

### 3. A slow or failing engine never holds the keyboard
- R8 However long the engine takes to answer, and whether it answers, fails or is interrupted, typed characters keep appearing at typing speed, the typed input is not lost, the failure is stated, and the session remains usable afterwards.
- A7 An engine that answers very slowly, fails or is interrupted neither delays nor loses typed characters, states the failure, and leaves the session usable; checked by the project's automated checks.

### 4. Nothing already offered is lost
- R9 Multi-line entry, pasting a large block, input history, continuing an earlier conversation, and reading answers and tool activity keep working as they did before.
- R10 Invoking the client outside an interactive session keeps its current behaviour and its current speed.
- A8 Multi-line entry, pasting a block, input history, continuing an earlier conversation, reading answers and tool activity, and invocation outside an interactive session all still behave as before; checked by the project's automated checks.
- A9 Review confirms that no offered capability was dropped for speed, that the checks whose premise was the withdrawn idle behaviour were replaced by checks of the behaviour that replaced it, and that no other check was removed or weakened; judged by review.

## Scope Boundaries

- Echo of typed input in the interactive session, independent of the engine's answer time and of any answer arriving.
- Editing keys acting on the visible input immediately: caret movement, deletion, history recall and pasting a block.
- Order and completeness of characters typed in quick succession, including while the client is waiting for an answer.
- An idle session that performs no engine work and produces no output of its own.
- Keeping what the session shows about tasks, the release, tool activity and the running answer tied to what the owner's own request produced.
- Preservation of a half-written sentence across an arriving answer or any other output.
- Responsiveness while the engine is slow, failing or interrupted, and usability of the session afterwards.
- Preserving every capability the client already offers and every existing check, replacing only the checks whose premise is deliberately withdrawn.
- No new client capabilities are added: the delivered feature set (proposing a task from a sentence, task and release state, accept and send back for rework, planning a milestone, run and pause, short session history) stays as it is.
- The repeated printing of the status message on scrolling or selection is not repaired here; that is a separate step of the same release.
- The loss of text selection and copying is not repaired here; that is a separate step of the same release.
- The real-terminal end-to-end verification driving the installed client in a real terminal session is not delivered by this task; it is a later step of the same release.
- Markdown, code and diff rendering in answers is not redesigned here.
- The engine's answers, its command surface and the Telegram gateway are unchanged.
- Invoking the client outside an interactive session keeps its current behaviour and is not redesigned here.
- No engine change is expected; this work belongs to the client alone.

## Risks

- The delay may also come from the engine's answer time rather than only from the client's own work; if so, fixing the echo alone may leave the client feeling slow in other ways and the owner may judge the work unmet.
- A partial repair may echo quickly yet still lose or reorder characters typed while an answer is arriving, which the owner would experience as a worse defect than the lag.
- Withdrawing the idle behaviour removes a way the owner currently sees progress without asking; if what the owner's own requests report turns out to be too sparse, progress visibility may be felt as lost.
- Replacing the checks that asserted the withdrawn idle behaviour may be read by the reviewer as weakening coverage, which would send the work back.
- This step's evidence is the project's own checks and review, while the real-terminal proof arrives later in the release; a result can therefore look complete here and still feel slow in the owner's terminal, which is how the defect reached the owner the first time.
- Terminal emulators present input and output differently, so an echo that is prompt in one terminal may not be in another.
- Touching the path that shows typed input risks disturbing the behaviour the same release still has to repair for scrolling and selection, so this work could conflict with the next step.

## Open Questions

- None.

## Assumptions

- The delay comes from the client's own work between the keypress and the screen rather than from the engine's answer time, so removing that work from the path of typing is what removes the delay.
- Progress about tasks, the release, tool activity and the running answer continues to reach the owner through the answer to the owner's own request, so withdrawing the idle behaviour removes no promised capability; this matches the release plan's assumption when it ordered this step.
- The checks that assert the withdrawn idle behaviour encode exactly the behaviour this work removes, so rewriting them to the new expectation is a premise change and not a weakening of coverage.
- No perceptible delay means a character is on screen within the time it takes to type the next one; the owner reported about half a second as the failure.
- The result is judged on an ordinary local session, not over a slow network or on an overloaded machine.
- The confirmed real-terminal proof of the whole release belongs to the dedicated later end-to-end step; this step is judged by the project's own checks and by review.
- The release version stays 0.5.0 and this step is one of the ordered steps of the replanned release.

## Related Documents

- docs/engine-contract.md
- releases/0.4.0/plan.md
- AGENTS.md
- FORGEL.md

## Revision History

- 1.2.0 — Work packages given explicit titles; implementation detail kept out of requirements, acceptance, constraints, goals, user stories, risks and assumptions.
- 1.1.0 — Requirements and acceptance grouped into cohesive work packages.
- 1.0.0 — Initial specification for the step that removes the typing delay in the replanned 0.5.0 release.
