# Task Spec: Release audit: A user who opens the detailed view of tool activity or edits input in a real ter

## Document Information

| Field | Value |
|-------|-------|
| Feature | Release audit: A user who opens the detailed view of tool activity or edits input in a real ter |
| Project | — |
| Task | `20261204170825_release-audit-a-user-who-opens-the-detai` |
| Plan | `` |
| Repository | `main` |
| Status | Specification |
| Version | 1.0.0 |
| Created | 2026-12-04T17:10:56+00:00 |
| Source | Plan `` |
| Author | Forgel requirements writer |

## Research

—

## Overview

The release that makes Forgel Code usable in a real terminal proves, on a real interactive terminal, typing, commands, scrolling, selection and copying, a diff before it is decided, markdown and code, output longer than the window, multi-line input and continuing a conversation — but two capabilities the client offers in that same session have no evidence at all: opening the detailed view of what the agent did, and editing the text being composed (moving the caret inside the line and inside a multi-line message, inserting and removing characters at the caret). The owner's acceptance depends on every offered capability being exercised in the real terminal and on the verification going red when any of them regresses, so a release that never shows these two responding cannot be accepted, and a user cannot trust that either of them still works.

**Outcome:** The release's automated real-terminal end-to-end verification drives the installed client in a real interactive terminal session and additionally exercises, as its own reported steps, opening the detailed view of the agent's activity and editing the text being composed, judging both on what the screen actually shows and on what the engine actually received. The verification passes on a correct client and reports a failing step — failing the whole run — when the detailed view does not respond, or when an edit of the input does not take effect. The release's evidence then covers every offered capability the client exposes in a session, and the report names, for each step, the expected outcome and the observed evidence.

## Product Intent

Forgel Code is the owner's everyday interactive terminal client over the Forgel engine, aiming at the experience of Claude Code: the owner opens it in a repository and works in it like in any well-behaved terminal application, trusting that everything the client offers actually works. Verification on simulated input is explicitly not accepted; the released experience must be proven in a real terminal, on a stable installed copy.

## User Experience

The owner opens the installed client in a terminal inside a repository, works, and can look in on exactly what the agent is doing and did — reading the detailed view of tool activity and returning to the ordinary view without losing the conversation — and can correct a message before sending it by moving the caret and editing inside the line and inside a message written over several lines. The release's report shows those two behaviours driven in a real terminal, with the screen evidence they were judged on, and the owner can rely on that report failing if either of them stops working.

## Roadmap

—

## Goals

- Close the release-audit gap: two offered capabilities of the client currently have no real-terminal evidence, and after this task no capability the client offers in a session is left without a reported step in the real-terminal verification.
- Make the real-terminal verification exercise the detailed view of the agent's activity and in-place editing of the text being composed, on the installed client, in a real terminal session.
- Make the verification fail when either capability stops responding, so the behaviour cannot regress silently.
- Keep the existing real-terminal evidence intact, and the run reproducible and offline.

## Non-Goals

- No new client capability is designed here: the two behaviours are exercised and, only where a real-terminal run shows they do not respond, repaired to the behaviour the release already promises.
- The Pareto client feature set already delivered (free sentence into a task, task and milestone state, accept or send back, start and pause, milestone planning, short session history) stays as it is.
- Typing responsiveness, scrollback, selection and copying, diffs with confirmation, markdown and code, long output, multi-line submission, interrupt and continuation are already verified by this release and are not re-specified, only kept intact.
- The engine's answer quality, the messaging gateway and the engine's chat mode are not the subject of this work.
- Verification that puts a simulated input source, a fake screen or a recorded transcript in place of the terminal is never delivery evidence and is not part of this scope.
- The release's audit, version assignment and publication are not part of this task; the task delivers the behaviour and the evidence the audit then judges.

## User Decisions

| ID | Decision | Source |
|----|----------|--------|
| — | The current Forgel Code client is unusable in a real terminal; the reported defects (status message reprinted on almost any terminal action such as scrolling or selection, selection immediately disappearing so text cannot be copied, input lag of roughly half a second) must be fixed rather than worked around. | D-018 |
| — | Verification must be a full end-to-end run in a real terminal (container-based or equivalent) covering the main usage scenarios — typing text, entering commands, scrolling, selection and copying, different answer formats such as diffs and markdown, and everything else in the requirements. | D-019 |
| — | Verification on stubs or simulated input does not count; the real client's terminal handling must be exercised. | D-020 |
| — | Replan the release: the already-started client work is carried into the new plan rather than discarded, the remaining work is re-cut into a new ordered step list, work proceeds by that order, followed by verification, audit and publication of 0.5.0. | D-025 |
| — | Changing the engine itself is permitted in this release when it is required to reach the agreed terminal experience; such changes must be justified in the task report. | D-026 |
| — | The owner will not hand-edit configuration or otherwise repair a misbehaving installer or client by hand; the delivered installation must work as shipped, including from a new terminal after install. | D-027 |
| — | The agent dialog must show tool calls and actions, diffs, Markdown-highlighted replies, and context/history, and must not be a single-threaded I/O loop — the detailed view of tool activity is a promised capability, not an optional one. | D-011 |
| — | The client must provide non-linear I/O, keyboard handling such as arrows, unlimited input length, and Markdown highlighting — editing inside the text being composed is a promised capability. | D-010 |

## Functional Requirements

- **FR-1**: During the session it drives in a real terminal, the verification opens the detailed view of what the agent did, and judges from what the screen shows that the view appeared and carried the activity of the session.
- **FR-2**: After reading the detailed view, the verification returns to the ordinary view and continues the session, and judges from what the screen shows that the conversation and the prompt are still there and the session remains usable.
- **FR-3**: Opening the detailed view is reported as its own step, with the outcome expected and the screen evidence it was judged on, and is reported as a failing step — failing the whole run — when the view does not appear or does not respond.
- **FR-4**: The verification edits the text being composed before it is sent: it moves the caret inside the line, inserts and removes characters at the caret, and sends the edited text.
- **FR-5**: The verification judges that the text sent arrived exactly as edited — corrections in place, nothing lost, nothing duplicated — and reports this as its own step with the expected and the observed outcome.
- **FR-6**: Editing the text being composed is reported as a failing step, failing the whole run, when an edit does not take effect, when the caret lands in the wrong place, or when the text that arrived differs from what the screen showed.
- **FR-7**: The verification edits a message written over several lines before sending it — moving the caret between its lines and changing text on more than one of them — and judges that the whole edited message, in order and with its line breaks, arrived.
- **FR-8**: Every capability the client offers in a session has at least one reported step of this real-terminal verification that exercises it, so that no offered capability is left with evidence only from something that bypasses the terminal.
- **FR-9**: A step that cannot be exercised is reported as a failure and never silently skipped, and one failing step fails the whole run.
- **FR-10**: The verification drives the installed, versioned client in a real terminal session and delivers its input to that session as the terminal's own events; a simulated input source, a stand-in screen or a recorded transcript is never evidence for the two capabilities covered here.
- **FR-11**: Every step and every check the verification already performs stays in place and unweakened, so nothing previously covered loses its evidence.

## User Stories

- As the owner working in a terminal, I want the detailed view of what the agent is doing and has done to work in my real terminal, so that I can follow the work and not only the final answer.
- As the owner, I want to move the caret and correct text inside the message I am writing, in one line and across several lines, so that I can fix a sentence before sending it instead of retyping it.
- As the owner, I want the release's real-terminal verification to show those two behaviours working, and to fail when they stop working, so that I can install a version and trust it rather than discovering the next breakage myself.

## Acceptance Criteria

- **AC-1**: On a real terminal, the run's report contains a step that opened the detailed view of the agent's activity, and the recorded screen evidence shows that view carrying the activity of the session. Judged by the release's automated end-to-end run reporting that step as passed.
- **AC-2**: The recorded evidence shows the session back in its ordinary view with the conversation and the prompt present, and the steps after it completed normally. Judged by the release's automated end-to-end run reporting success for those steps.
- **AC-3**: With the detailed view made unresponsive, the run fails and names that step instead of reporting success. Judged by review of the step's reported behaviour and of the run's own failure in that condition.
- **AC-4**: On a real terminal, the recorded evidence shows text edited in place — caret moved, characters inserted and removed — and shows the text that arrived matching the edited text exactly. Judged by the release's automated end-to-end run reporting that step as passed.
- **AC-5**: With in-place editing made ineffective, the run fails and names that step rather than passing. Judged by review of the step's reported behaviour and of the run's own failure in that condition.
- **AC-6**: On a real terminal, the recorded evidence shows a message written over several lines edited on more than one of its lines, and the whole edited message arriving with its line breaks in order. Judged by the release's automated end-to-end run reporting that step as passed.
- **AC-7**: The run's report lists, step by step, every capability the client offers in a session — including the detailed view of tool activity and in-place editing — each with its expected outcome and the evidence it was judged on, and none skipped. Judged by review of the recorded report.
- **AC-8**: Both capabilities are exercised through the client's own terminal session, with no stand-in for the terminal or for its input. Judged by review of the recorded evidence.
- **AC-9**: Every step and check the run performed before this task is still present and unweakened, and the whole run still succeeds on a correct client. Judged by the release's automated end-to-end run reporting success.

## Work Packages

### 1. Detailed view of the agent's activity, proven in a real terminal
- During the session it drives in a real terminal, the verification opens the detailed view of what the agent did, and judges from what the screen shows that the view appeared and carried the activity of the session.
- After reading the detailed view, the verification returns to the ordinary view and continues the session, and judges from what the screen shows that the conversation and the prompt are still there and the session remains usable.
- Opening the detailed view is reported as its own step, with the outcome expected and the screen evidence it was judged on, and is reported as a failing step — failing the whole run — when the view does not appear or does not respond.
- On a real terminal, the run's report contains a step that opened the detailed view of the agent's activity, and the recorded screen evidence shows that view carrying the activity of the session. Judged by the release's automated end-to-end run reporting that step as passed.
- The recorded evidence shows the session back in its ordinary view with the conversation and the prompt present, and the steps after it completed normally. Judged by the release's automated end-to-end run reporting success for those steps.
- With the detailed view made unresponsive, the run fails and names that step instead of reporting success. Judged by review of the step's reported behaviour and of the run's own failure in that condition.

### 2. Editing the text being composed in place, proven in a real terminal
- The verification edits the text being composed before it is sent: it moves the caret inside the line, inserts and removes characters at the caret, and sends the edited text.
- The verification judges that the text sent arrived exactly as edited — corrections in place, nothing lost, nothing duplicated — and reports this as its own step with the expected and the observed outcome.
- Editing the text being composed is reported as a failing step, failing the whole run, when an edit does not take effect, when the caret lands in the wrong place, or when the text that arrived differs from what the screen showed.
- On a real terminal, the recorded evidence shows text edited in place — caret moved, characters inserted and removed — and shows the text that arrived matching the edited text exactly. Judged by the release's automated end-to-end run reporting that step as passed.
- With in-place editing made ineffective, the run fails and names that step rather than passing. Judged by review of the step's reported behaviour and of the run's own failure in that condition.

### 3. Editing a message written over several lines
- The verification edits a message written over several lines before sending it — moving the caret between its lines and changing text on more than one of them — and judges that the whole edited message, in order and with its line breaks, arrived.
- On a real terminal, the recorded evidence shows a message written over several lines edited on more than one of its lines, and the whole edited message arriving with its line breaks in order. Judged by the release's automated end-to-end run reporting that step as passed.

### 4. Full coverage of offered capabilities with no skipped step and unchanged evidence
- Every capability the client offers in a session has at least one reported step of this real-terminal verification that exercises it, so that no offered capability is left with evidence only from something that bypasses the terminal.
- A step that cannot be exercised is reported as a failure and never silently skipped, and one failing step fails the whole run.
- The verification drives the installed, versioned client in a real terminal session and delivers its input to that session as the terminal's own events; a simulated input source, a stand-in screen or a recorded transcript is never evidence for the two capabilities covered here.
- Every step and every check the verification already performs stays in place and unweakened, so nothing previously covered loses its evidence.
- The run's report lists, step by step, every capability the client offers in a session — including the detailed view of tool activity and in-place editing — each with its expected outcome and the evidence it was judged on, and none skipped. Judged by review of the recorded report.
- Both capabilities are exercised through the client's own terminal session, with no stand-in for the terminal or for its input. Judged by review of the recorded evidence.
- Every step and check the run performed before this task is still present and unweakened, and the whole run still succeeds on a correct client. Judged by the release's automated end-to-end run reporting success.

## Scope Boundaries

- Extending the release's automated real-terminal end-to-end verification so it exercises the detailed view of the agent's tool activity.
- Extending that same verification so it exercises in-place editing of the text being composed, in a single line and in a multi-line message.
- Making both steps separate, reported steps with an expected outcome and the observed evidence, so one of them failing fails the whole run.
- Proving the verification still passes on a correct client and reports failure when either capability stops responding.
- Keeping every existing step and check of the real-terminal verification in place and unweakened.
- No new client capability is designed here: the two behaviours are exercised and, only where a real-terminal run shows they do not respond, repaired to the behaviour the release already promises.
- The Pareto client feature set already delivered (free sentence into a task, task and milestone state, accept or send back, start and pause, milestone planning, short session history) stays as it is.
- Typing responsiveness, scrollback, selection and copying, diffs with confirmation, markdown and code, long output, multi-line submission, interrupt and continuation are already verified by this release and are not re-specified, only kept intact.
- The engine's answer quality, the messaging gateway and the engine's chat mode are not the subject of this work.
- Verification that puts a simulated input source, a fake screen or a recorded transcript in place of the terminal is never delivery evidence and is not part of this scope.
- The release's audit, version assignment and publication are not part of this task; the task delivers the behaviour and the evidence the audit then judges.

## Risks

- The gap may be missing behaviour rather than missing evidence: if the detailed view or in-place editing does not respond in the real terminal at all, this task grows from adding steps into repairing the client's handling of input and its drawing of the screen, which is larger than the audit assumed.
- An edit of the input can be indistinguishable on the screen from the client redrawing the whole line, so a naive judgement could pass without the caret ever moving; the proof must rest on where the correction lands in what arrives at the engine.
- Reading the detailed view may itself reprint or redraw, which would re-open the very defect this release fixes; the new step must not become a way for the earlier reported behaviour to return unnoticed.
- The detailed view may depend on activity that is absent or already finished when the step runs, making the step unreliable instead of proving responsiveness; the moment and the content it expects must be chosen so a correct client always satisfies it.
- Real-terminal runs are the slowest part of the release's checks; two additional steps can make the run take longer than its checks allow and fail it for timing rather than for behaviour.
- The two capabilities may be exercised only in whichever terminal the run provides, while the owner uses other common terminals; a difference there would leave the evidence narrower than the promise.
- A passing run can still be produced by a step that judges a stand-in instead of the terminal, which the owner rejected; the evidence must stay the screen itself and what arrived at the engine.
- The audit may read the new report as covering only what the step text names; unless the whole set of offered capabilities is listed together, the same gap reappears for the next capability.

## Open Questions

- None.

## Assumptions

- The client already offers both a detailed view of the agent's activity and in-place editing of the text being composed, inside the same interactive session the release verifies; the gap this task closes is the missing real-terminal evidence for them.
- The detailed view is opened and left from the ordinary session view, and reading it neither ends nor restarts the session.
- Where a real-terminal run shows one of these capabilities does not respond, repairing it to the behaviour the release already promises belongs to this task rather than being a new feature.
- 'Edited in place' means the correction happens inside text already typed, at the caret, and the corrected text is what is then sent — not that the old text is discarded and retyped.
- The step report the run already produces is where the two new steps are described, with their expected outcome and observed evidence, so the owner and the audit read one report as before.
- The two additional steps take little time compared with the session the run already drives, so the run stays within the time its checks allow.
- The engine reports the activity of a session well enough that the detailed view has something to show while the run is driving it.

## Related Documents

- tests/e2e/README.md

## Revision History

- 1.0.0 — Initial specification for the release-audit gap: the detailed view of tool activity and in-place editing of the input are exercised by the real-terminal end-to-end verification, with the evidence the release's checks produce.
- 1.1.0 — Grouped requirements and acceptance into cohesive work packages; removed implementation detail and any test command or automated check from requirements, acceptance, constraints, goals, user stories, risks and assumptions.
- 1.2.0 — Every work package given an explicit title.
- 1.3.0 — Reworded risks and constraints so no operational or implementation wording remains.
