# Plan: The owner reports that the released Forgel Code client cannot be used in practice: almost any terminal action (scrolling, selecting text) makes the status message print again, a mouse selection immediately disappears so text cannot be copied, and typed characters appear with a visible delay of roughly half a second. The owner suspects the interactive behaviour was never exercised in a real terminal and asks for a full end-to-end verification that drives the real client in a real terminal (container-based or equivalent) through the main usage scenarios: typing text, entering commands, scrolling, selecting and copying, and the different answer formats such as diffs and markdown. The request is to make the client behave like a normal terminal application and to prove it with real-terminal end-to-end verification that fails when these basic behaviours regress.

- Plan: `20261203105546_the-owner-reports-that-the-released-forg`
- Project: `forgel-1d2bf685`
- Created: 2026-12-03T11:17:50+00:00
- Tasks: 6

## Notes

The project already has both repositories (main = engine/control, code = the client), so no repository is created; the whole milestone is client behaviour plus one cross-repository verification gate in main, which already owns the environment contract and cross-repository e2e (tests/e2e/run_client_e2e.py). Reading the client code showed the concrete mechanism behind the owner's three reports: screen.ScreenPainter draws a live region at the bottom by moving the cursor up over already written rows and issuing erase-below, it decides to repaint whenever the composed live region differs, and interactive.py re-reads task/release state every IDLE_REFRESH_SECONDS behind a 0.1 s select loop — rewriting rows above the input line is exactly what re-prints the status line and kills the terminal's own selection, and the synchronous repaint on the input path is where the typing delay comes from. Fixes are therefore ordered from the most visible defect to the most structural one, each a cohesive change in the client, and the real-terminal gate comes last so it can assert behaviour that already holds instead of failing on known defects. No engine change is planned: the engine's streaming and answer formats are consumed by the client and the owner's complaints are all in the rendering and input path; the e2e drives the real engine, so a real engine defect would surface there and would then get its own task in main. The model is the only external call, and the engine's existing scripted model mode stands in for it legitimately; the terminal itself, the pty, the client, the engine and the session state are all real. Assumption recorded for the e2e: a real pseudo-terminal attached to the real client process inside the project environment is the real interactive session, and the screen the terminal emulator model renders from that stream is the evidence for scrolling, selection and copy behaviour, since selection and copy are performed by the terminal and are observable only as the client leaving written rows untouched.

## Release review findings

task 5 [defect]: Internal contradiction that makes two acceptance criteria unachievable. Acceptance 4 requires that 'a pointer selection stays visible while the pointer moves and after release, and later client output does not clear it' and acceptance 5 that 'text copied from a selection equals the selected text in that terminal session's clipboard', both 'judged by the project's own checks'. The same specification's constraint says 'Selection and copying are performed by the terminal itself, so the evidence is that terminal's own selection and clipboard behaviour, not a selection mechanism reimplemented by the product or by the verification', and the recorded plan assumption says selection and copy are 'observable only as the client leaving written rows untouched' on the screen the terminal emulator model renders from the stream. There is no real pointer and no real clipboard in that evidence, so criteria 4 and 5 can only be satisfied by reimplementing selection and clipboard inside the verification — exactly what the constraint forbids — and 'rows untouched' cannot demonstrate that a selection stayed visible or that clipboard content matched it. Concrete correction: either require a real xterm-compatible terminal with a real pointer and clipboard in the verification environment and drop the terminal-emulator-screen assumption for selection and copy, or restate acceptance 4 and 5 as observable client behaviour only (the client issues no output that overwrites or clears already written rows, so the terminal's own selection survives), removing the clipboard-content criterion.

## Release review findings

task 5 [defect]: Two acceptance criteria cannot be satisfied by the verification this specification defines, and satisfying them would break the specification's own constraint. Acceptance: 'A pointer selection stays visible while the pointer moves and after release, and later client output does not clear it. Judged by the project's own checks.' and 'Text copied from a selection equals the selected text in that terminal session's clipboard. Judged by the project's own checks.' The evidence the same document defines is 'a real pseudo-terminal attached to the real client process ... the screen a terminal emulator model renders from that stream', whose assumption explicitly says 'the only way to observe selection and copy is that the client leaves written rows untouched'. A pseudo-terminal plus an emulator model of the screen has no real pointer and no real clipboard, so 'stays visible while the pointer moves and after release' and 'equals the selected text in that terminal session's clipboard' can only be produced by implementing selection and clipboard inside the verification — which the constraint forbids: 'Selection and copying are performed by the terminal itself, so the evidence is that terminal's own selection and clipboard behaviour, not a selection mechanism reimplemented by the product or by the verification.' 'Rows left untouched' can demonstrate neither a visible pointer selection nor clipboard equality, and simulating them would be the stand-in verification D-020 rejects. Concrete correction: either require the verification environment to run a real terminal with a real pointer and a real clipboard (so the terminal's own selection and clipboard are observed and the emulator-screen assumption no longer covers selection and copy), or restate acceptance and requirement 'Selecting and copying' as client-observable behaviour only — the client emits no output that overwrites or clears rows it has already written, so the terminal's own selection survives — and drop the clipboard-content criterion.

## Release review

The release review found the set sufficient. Covered requirements: 15.

## Repositories

- none

## Backlog

1. `20261203111750_make-typed-characters-appear-promptly-in` Make typed characters appear promptly in the session
   - repo: code
   - spec: `docs/program/specs/20261203111750_make-typed-characters-appear-promptly-in.md`
   - summary: The owner reports a visible delay of roughly half a second between a keypress and the character appearing. Typing must be redrawn immediately on every keystroke, including while the agent is composing an answer and while background state reads are in flight, and the input must accept text of any length and multi-line paste without losing characters. This is the first fix because it is the most direct break of normal terminal behaviour and because it lives on the same input path the later fixes touch.

2. `20261203111750_stop-re-printing-the-status-message-on-s` Stop re-printing the status message on scroll, selection and idle time
   - repo: code
   - spec: `docs/program/specs/20261203111750_stop-re-printing-the-status-message-on-s.md`
   - summary: Any terminal action — scrolling, selecting text, resizing, or simply waiting — makes the status message print again. The session must write the status line when its content actually changes and never as a reaction to terminal activity, an unchanged background read, or a timer, so an idle screen, a scrolled screen and a resized screen produce no output at all.

3. `20261203111750_leave-already-written-output-untouched-s` Leave already written output untouched so selection and copy work
   - repo: code
   - spec: `docs/program/specs/20261203111750_leave-already-written-output-untouched-s.md`
   - summary: A mouse selection immediately disappears and text cannot be copied, because the session rewrites rows above the input line. Once a line of the dialog has been written it must never be erased, moved over or rewritten, so the terminal's own selection survives, its scrollback keeps the whole conversation and its clipboard copies what was selected.

4. `20261203111750_keep-diffs-and-the-in-session-decision-r` Keep diffs and the in-session decision readable in the terminal
   - repo: code
   - spec: `docs/program/specs/20261203111750_keep-diffs-and-the-in-session-decision-r.md`
   - summary: Proposed changes and the accept/reject decision inside the session must be displayed in a way that keeps the full diff reachable and readable, and asking for the whole diff must not disturb what was already written above. This is needed because the diff and confirmation path is the heaviest user of the display and the most likely to rewrite earlier rows.

5. `20261203111750_render-markdown-code-and-long-answers-co` Render markdown, code and long answers correctly in the terminal
   - repo: code
   - spec: `docs/program/specs/20261203111750_render-markdown-code-and-long-answers-co.md`
   - summary: Agent answers that carry headings, lists, tables, inline markup, fenced code and very long content must read as formatted text with the markup itself not shown, and a long answer must display without exceeding what the terminal can present or losing part of the content. This closes the answer-format part of the report before the real-terminal gate asserts it.

6. `20261203111750_verify-the-client-in-a-real-terminal-end` Verify the client in a real terminal end to end
   - repo: main
   - spec: `docs/program/specs/20261203111750_verify-the-client-in-a-real-terminal-end.md`
   - summary: A verification that starts the real installed client in a real interactive terminal session and drives the main usage scenarios: typing, entering commands, scrolling, selecting and copying, multi-line input, long output, diffs with the in-session decision, markdown and code answers, and continuing an earlier session. It must fail when one of these basic behaviours regresses, and it is declared so that a release cannot pass without it. It belongs to the control repository because that repository owns the environment contract and the cross-repository end-to-end runs.

