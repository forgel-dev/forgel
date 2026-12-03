# Feature: Forgel Code: usable terminal session and real-terminal end-to-end verification (release 0.5.0, replanned)

## Document Information

| Field | Value |
|-------|-------|
| Feature | Forgel Code: usable terminal session and real-terminal end-to-end verification (release 0.5.0, replanned) |
| Project | `forgel-1d2bf685` |
| Task | — |
| Plan | — |
| Repository | — |
| Status | New |
| Version | 1.0.0 |
| Created | 2026-12-03T11:38:20+00:00 |
| Source | Local console request (local) |
| Author | Forgel project agent |

## Research

- None recorded.

## Overview

The released Forgel Code client is unusable in a normal terminal: nearly any terminal action (scrolling, selecting text) reprints the status message, a mouse selection immediately disappears so nothing can be copied, and typed characters appear with roughly half a second of lag. The owner treats this as proof that the interactive behaviour was never exercised in a real terminal and requires the client to behave like a normal terminal application, proven by automated end-to-end verification that drives the real client in a real terminal session (container-based or equivalent) across the main usage scenarios — typing, commands, scrolling, selection and copying, diffs, markdown and code, long output, multiline input, session continuation. On the owner's instruction the release has been replanned: the already-started client work, including the in-flight work on typing responsiveness, is carried into a new ordered step list rather than discarded, work proceeds by that order, and the result is audited and published as Forgel Code 0.5.0 in the client repository.

## Product Intent

Forgel Code is the owner's everyday interactive terminal client over the Forgel engine, aiming at the experience of Claude Code. The owner wants to open it in a repository and work in it like in any well-behaved terminal application: typing is instant, the screen is stable, the terminal's own scrolling and text selection work, and everything the client promises in its answers (diffs, markdown and code, long output, multiline input, continued session) actually works in a real terminal. Verification that only exercises simulated input is explicitly not accepted; the released experience must be proven in a real terminal, against a stable installed copy rather than a working checkout. Because the previous iteration produced an unusable client, this release is being replanned rather than patched blindly: the client work already started is preserved, the remaining work is re-cut into an ordered list of steps, each step must pass verification before the next, and the release is then audited as a whole and published as Forgel Code 0.5.0.

## User Experience

The owner runs the installed client in a terminal inside a repository. Typed characters appear as they are typed; nothing is redrawn or reprinted because of typing, idling, scrolling or resizing the window. Scrolling through earlier output with the mouse wheel or keys shows the earlier content normally, without extra status lines appearing and without duplication. Selecting text with the mouse keeps the selection while dragging and after the button is released, and the selected text can be copied into the system clipboard. Everything the client offers works in that session: multi-line input, commands, a detailed view of tool activity, diffs shown with a confirmation step, markdown and code without broken formatting, long output, and continuing an earlier conversation. Delivery of this behaviour is only accepted when an automated real-terminal run demonstrates it and fails if any of it regresses. This replaces the current situation where the installed client reprints its status on every terminal event, loses selections, lags on input, and was apparently never checked in a real terminal.

## Roadmap

- None stated.

## Goals

- Typed characters appear in the interface as they are typed, without a perceptible delay (the reported lag is roughly half a second).
- Typing, idling, scrolling, selecting text or resizing the terminal window does not print or reprint the status or informational message.
- Any status or informational message about the current session appears once for the state it describes and is not repeated while that state does not change.
- The interface does not flicker or redraw visibly in response to typing, idling, scrolling, selection or window resizing.
- Scrolling to earlier output shows that earlier content as it was produced, without duplication, reordering or interleaved repeated lines.
- A text selection made with the mouse or trackpad stays visible while the pointer moves and after the button is released, and is not cleared by the client's own output.
- Selected text can be copied into the system clipboard by the usual means of the terminal, and the copied content equals the text that was selected.
- Resizing the terminal window keeps the current view readable and does not produce repeated output or a corrupted view.
- Interrupting the running activity returns to the prompt with a usable view, and the session can continue afterwards.
- Everything the client offers works in a real terminal session: entering and editing text, submitting commands, reading the detailed activity view, reading a diff before confirming it, reading markdown and code with correct formatting, reading output longer than the window, multi-line input, and continuing an earlier conversation.
- A delivery of the client includes an automated end-to-end verification that drives the real client in a real terminal session and covers at least typing text, entering commands, scrolling through earlier output, selecting and copying text, a diff with confirmation, a markdown and code answer, output longer than the window, multi-line input and session continuation.
- The end-to-end verification reports a failure when the client prints a repeated status message on scrolling or selection, when a selection is lost, when typing is perceptibly delayed, when formatting is broken, or when an offered capability does not respond.
- The release is carried by an ordered list of steps produced by the replan: the client work already started (including the in-flight work on typing responsiveness) is carried over rather than restarted, and work advances by that order, each step passing verification before the next, until the release is audited.
- Publication of the release includes the versioned client artefact (tag and release page) so the owner can install and use a fixed, stable copy rather than running from a repository checkout.

## Non-Goals

- No new product capabilities are added beyond fixing terminal usability and adding the real-terminal end-to-end verification; the Pareto client feature set already delivered (say, status, tasks, accept/rework, plan, run/pause, session history) stays as it is.
- Verification built on simulated input sources or stand-in components does not count as delivery evidence.
- The Telegram gateway, the engine's chat mode and the engine's answer quality are not the subject of this work and are not redesigned here.
- A from-scratch replacement of the client is not the intent: the delivered client is repaired and proven, not rebuilt as a different product; reworking its input and rendering path where the reported defects require it is in scope.
- No manual, human-watched acceptance run is required as the only proof; the owner will not be asked to fix the installer or the client by hand.

## User Decisions

| ID | Decision | Source |
|----|----------|--------|
| D-018 | The current Forgel Code client is unusable in a real terminal; the reported defects (status message reprinted on almost any terminal action such as scrolling or selection, selection immediately disappearing so text cannot be copied, input lag of roughly half a second) must be fixed rather than worked around. | Owner message, 2026-12-02: «на данный момент пользоваться невозможно… почти любое действие в терминале (прокрутка, выделение текста) приводит к повторному выводу статусного сообщения… текст не копируется — выделение сразу слетает… ввод работает с большой задержкой» |
| D-019 | Verification must be a full end-to-end run in a real terminal (container-based or equivalent) covering the main usage scenarios — typing text, entering commands, scrolling, selection and copying, different answer formats such as diffs and markdown, and everything else in the requirements. | Owner message, 2026-12-02: «нужен полноценный e2e в реальном терминале (докер или что-то такое) покрывающий основные сценарии использования (ввод текста, ввод команд, скролл, выделение, разные форматы ответа — диффы, маркдаун и т.д., всё что есть в требованиях)» |
| D-020 | Verification on stubs or simulated input does not count; the real client's terminal handling must be exercised. | Owner message, 2026-12-02: «Скорее всего e2e тестирование не проводилось либо проводилось на каких-то заглушках» — recorded as an explicit non-acceptance of stand-in verification |
| D-025 | Replan the release: the already-started client work is carried into the new plan rather than discarded, the remaining work is re-cut into a new ordered step list, and work proceeds by that order, followed by verification, audit and publication of 0.5.0. | Owner: «Перепланируй релиз» (repeated); the replan superseded one task, created the new ordered task list, and carried the in-flight typing-responsiveness work and its files into the new plan |
| D-026 | Changing the engine itself is permitted in this release when it is required to reach the agreed terminal experience; such changes must be justified in the task report. | Owner: «Да можешь менять движок в этом релизе если это требуется» |
| D-027 | The owner will not hand-edit configuration (e.g. PATH) or otherwise repair a misbehaving installer by hand; the delivered installation must work as shipped, including from a new terminal after install. | Owner: «Я НЕ БУДУ НИЧЕГО ДОПИСЫВАТЬ ЭТО НЕПРАВИЛЬНО СРАБОТАВШИЙ УСТАНОВЩИК — НУЖНО ЕГО ЧИНИТЬ»; and earlier: a stable installed copy is required rather than running from a repository checkout |

## Functional Requirements

- **FR-1**: FR-1: Typed characters appear in the interface as they are typed, without a perceptible delay.
- **FR-2**: FR-2: Typing, idling, scrolling, selecting text or resizing the terminal window does not print or reprint the status or informational message.
- **FR-3**: FR-3: Any status or informational message about the current session appears once for the state it describes and is not repeated while that state does not change.
- **FR-4**: FR-4: The interface does not flicker or redraw visibly in response to typing, idling, scrolling, selection or window resizing.
- **FR-5**: FR-5: Scrolling to earlier output shows that earlier content as it was produced, without duplication, reordering or interleaved repeated lines.
- **FR-6**: FR-6: A text selection made with the mouse or trackpad stays visible while the pointer moves and after the button is released, and is not cleared by the client's own output.
- **FR-7**: FR-7: Selected text can be copied into the system clipboard by the usual means of the terminal, and the copied content equals the text that was selected.
- **FR-8**: FR-8: Resizing the terminal window keeps the current view readable and does not produce repeated output or a corrupted view.
- **FR-9**: FR-9: Interrupting the running activity returns to the prompt with a usable view, and the session can continue afterwards.
- **FR-10**: FR-10: Everything the client offers works in a real terminal session: entering and editing text, submitting commands, reading the detailed activity view, reading a diff before confirming it, reading markdown and code with correct formatting, reading output longer than the window, multi-line input, and continuing an earlier conversation.
- **FR-11**: FR-11: A delivery of the client includes an automated end-to-end verification that drives the real client in a real terminal session and covers at least typing text, entering commands, scrolling through earlier output, selecting and copying text, a diff with confirmation, a markdown and code answer, output longer than the window, multi-line input and session continuation.
- **FR-12**: FR-12: The end-to-end verification reports a failure when the client prints a repeated status message on scrolling or selection, when a selection is lost, when typing is perceptibly delayed, when formatting is broken, or when an offered capability does not respond.
- **FR-13**: FR-13: The end-to-end verification uses the real interactive client and a real terminal session; simulated input sources or stand-in components that bypass the client's own screen handling do not satisfy this requirement.
- **FR-14**: FR-14: The release is carried by an ordered list of steps produced by the replan; the client work already started — including the in-flight work on typing responsiveness — is carried into the new plan and not discarded or duplicated, and work then proceeds by the new order, with each step verified before the next.
- **FR-15**: FR-15: Where the agreed terminal experience cannot be reached within the client alone, the engine may be changed; every such change is justified in the task report.
- **FR-16**: FR-16: After the replanned steps complete, the release is audited as a whole and published as Forgel Code 0.5.0 with its version tag and release page; if publication is blocked, the blocker is stated explicitly with the concrete next step.

## User Stories

- None stated.

## Acceptance Criteria

- **AC-1**: AC-1: In a real terminal session, typing a sentence shows each character as it is typed, with no perceptible delay between keypress and appearance.
- **AC-2**: AC-2: In a real terminal session, scrolling up and down through the session output adds no extra status or informational lines and shows earlier content unchanged.
- **AC-3**: AC-3: In a real terminal session, idling and resizing the window produce no repeated output and no visible flicker or corrupted view.
- **AC-4**: AC-4: In a real terminal session, a selection made with the pointer remains after release and the copied text matches the selected text.
- **AC-5**: AC-5: In a real terminal session, a diff is shown before it is confirmed, markdown and code are formatted correctly, and output longer than the window can be read by scrolling.
- **AC-6**: AC-6: In a real terminal session, multi-line input is entered and submitted, an interrupt returns to a usable prompt, and an earlier conversation continues.
- **AC-7**: AC-7: The automated real-terminal end-to-end verification runs the scenarios above and passes on a correct client; when any of the reported defects is reintroduced the verification fails.
- **AC-8**: AC-8: Repository review confirms that every offered capability was exercised in the real-terminal verification rather than through simulated input.
- **AC-9**: AC-9: The release runs on an ordered step list produced by the replan, with the in-flight client work carried over, and the pipeline advances through it without requiring new owner input.
- **AC-10**: AC-10: The release is published as Forgel Code 0.5.0 (version tag and release page present) in the client repository, or the exact blocker and the concrete next step are reported instead.
- **AC-11**: AC-11: A freshly installed, versioned copy of the client passes the reported checks in a real terminal: scrolling and selecting do not reprint status, selection survives and copies, and typing is immediate.

## Work Packages

—

## Scope Boundaries

- No new product capabilities are added beyond fixing terminal usability and adding the real-terminal end-to-end verification; the Pareto client feature set already delivered (say, status, tasks, accept/rework, plan, run/pause, session history) stays as it is.
- Verification built on simulated input sources or stand-in components does not count as delivery evidence.
- The Telegram gateway, the engine's chat mode and the engine's answer quality are not the subject of this work and are not redesigned here.
- A from-scratch replacement of the client is not the intent: the delivered client is repaired and proven, not rebuilt as a different product; reworking its input and rendering path where the reported defects require it is in scope.
- No manual, human-watched acceptance run is required as the only proof; the owner will not be asked to fix the installer or the client by hand.
- Only fixing terminal usability and adding the real-terminal end-to-end verification is in scope; the already-delivered Pareto client feature set stays as it is.
- Delivery evidence must be behavioural: the automated run drives the actual interactive client in an actual terminal session; a container-based terminal environment is acceptable, a simulated input source is not.
- Terminals in ordinary use must benefit: the default macOS terminal, iTerm2 and common Linux xterm-compatible terminals.
- The verification must be reproducible on the project's machines without a human watching the screen.
- Engine changes are allowed in this release only where strictly required, and each must be justified in the task report; the engine's answers stay unchanged otherwise.
- The owner will not perform manual repair work (editing PATH, fixing the installer by hand) as part of acceptance; the installed artefact must work as delivered.
- Existing repository checks stay in place and are extended, not weakened.
- The client remains a thin client over the engine, talking to it through the engine's parameterised, machine-readable commands; no second integration path is introduced.
- Work advances strictly in the order of the replanned step list; a step that has not passed verification does not release the next one.

## Risks

- The root cause may be a timer-driven state refresh that reprints the status line; fixing only the visible symptom without making rendering event-driven would leave the defect in place.
- The input lag may be partly in the engine round trip rather than the client's rendering, in which case the fix may require the engine change the owner permitted, expanding scope.
- Terminal-emulator differences (default macOS Terminal, iTerm2, Linux xterm-compatible) can make selection and scrollback behave differently, so a fix validated in one terminal may not hold in another.
- Reproducing system clipboard behaviour inside a container-based verification may be unreliable; if the clipboard service is stubbed, the verification risks becoming the very stand-in the owner rejected.
- Repeated replans can lose, duplicate or reorder work that was already done or in flight, wasting effort or leaving a gap in the acceptance evidence.
- Publication has stalled before (missing tag, GitHub access, stray files in the change set); the release could again reach a green verdict without an installable 0.5.0 artefact, and post-install behaviour in a new terminal can still differ from what the verification saw.
- If the client's renderer was originally built on a simulated terminal, the real-terminal defects may be structural rather than local, making the repair larger than the step plan assumes.

## Open Questions

- What is the definitive terminal matrix for the automated verification (which emulators and which OS images), and is Linux-only acceptable as proof for macOS terminals?
- How is the system clipboard asserted inside the containerised terminal so that it is genuinely the terminal's clipboard rather than a stub?
- Will engine changes be needed at all for this scope, and if so, which behaviour of the engine changes?
- What is the current step-by-step state of the replanned list — which steps are already complete, which is in flight, and which conditions would trigger another replan instead of progress?

## Assumptions

- The repeated status output comes from the client refreshing the session state on a timer and reprinting the status line; rendering must become event-driven and only on actual change.
- The input lag is caused by the client's own input/rendering path rather than by the engine's response time; it must be profiled when fixing, and this is where the in-flight carried-over work already sits.
- Standard xterm-compatible behaviour for scrollback, pointer selection and clipboard is expected, rather than a custom selection mechanism inside the client.
- A containerised terminal environment with a virtual display is acceptable for the automated verification, and the environment provides a clipboard service.
- Perceptible delay means a character appearing after the keypress is noticeable to a person typing normally (the owner reports roughly half a second).
- A status message may appear once per state change and must not be repeated while the state stays the same.
- The replan preserves the already-started client work as input to the new plan rather than restarting it; the resulting ordered task list lives in the release plan for the client repository.
- The release version stays 0.5.0 after the replan.
- Publication requires GitHub access; earlier releases showed that publication can stall on access or on stray files in the change set, so the audit must resolve or report such blockers explicitly.

## Related Documents

- `docs/program/decisions.md`
- `docs/program/state.md`

## Revision History

- 1.0.0 — 2026-12-03 — Initial request recorded.
