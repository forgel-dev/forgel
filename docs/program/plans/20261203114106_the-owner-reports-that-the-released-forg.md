# Plan: The owner reports that the released Forgel Code client cannot be used in practice: almost any terminal action (scrolling, selecting text) makes the status message print again, a mouse selection immediately disappears so text cannot be copied, and typed characters appear with a visible delay of roughly half a second. The owner suspects the interactive behaviour was never exercised in a real terminal and asks for a full end-to-end verification that drives the real client in a real terminal (container-based or equivalent) through the main usage scenarios: typing text, entering commands, scrolling, selecting and copying, and the different answer formats such as diffs and markdown. The request is to make the client behave like a normal terminal application and to prove it with real-terminal end-to-end verification that fails when these basic behaviours regress.

- Plan: `20261203114106_the-owner-reports-that-the-released-forg`
- Project: `forgel-1d2bf685`
- Created: 2026-12-03T12:03:19+00:00
- Tasks: 5

## Notes

Both products already exist in the project graph — the engine (`main`) and the client (`code`) — so no repository is created or added. Order: the three reported defects are fixed first, in the order the owner experienced them (status printed again, selection lost, typing lag), then answers are drawn as structure, and only then is the real-terminal end-to-end run built and declared, because a gating end-to-end run that fails cannot let any earlier task pass; placing it last keeps the gate green from the moment it exists. Root cause as far as the code shows: the session keeps a redrawn "live region" below the dialog and re-reads engine state on a half-second cycle, so any terminal action lands on writes that erase written rows and repeat the status line, while input waits behind that work; answers on the terminal path are drawn as plain wrapped text, so markdown, code fences and tables never reach the terminal as structure — that is why the formats get their own task. Each fix is stated as observable behaviour and judged by the repository test gate plus review, with no stub of user behaviour. The real-terminal run is expected to be container-based with a real pseudo-terminal and the terminal's own selection and copy (a real terminal emulator under a virtual display, or the terminal's own copy mode), driving the client exactly as installed; it needs Docker available in the sandbox, and if the sandbox has none the task blocks with that cause — that is the correct outcome, never a deferred check. Assumption: progress is shown from the answer stream, so dropping periodic engine polling while the owner is idle removes no promised capability. No external reference or research was needed: the goal names no reference product and the defects are observable in the project's own code.

## Release review findings

task 0 [defect]: The task is scoped to repository `code`, but its Constraints both permit a second repository's change and forbid it: "The engine may be changed only where this behaviour cannot be delivered otherwise, and every such change is called out with its reason." and, in the same list, "This step changes only the client; the engine is touched only under the justification above." A task delivers one change in exactly one repository, so an allowed engine change inside a `code` task is process-incompatible (the runtime commits only the task repository's files) and the two constraint statements contradict each other. Correction: remove the engine-change allowance from this task and make the constraint unambiguous that only the client is changed; if an engine change is genuinely required, it must be its own task in the engine repository (the recorded permission to change the engine, D-017/D-022, is delivered by such a task, not by an allowance embedded in a client task).

## Release review

The release review found the set sufficient. Covered requirements: 9.

## Repositories

- none

## Backlog

1. `20261203120319_write-nothing-while-the-owner-is-not-typ` Write nothing while the owner is not typing
   - repo: code
   - spec: `docs/program/specs/20261203120319_write-nothing-while-the-owner-is-not-typ.md`
   - summary: Idling, scrolling, selecting text and resizing the window must produce no output at all: the state of the work and the progress of a request are stated once, in the flow of what the session writes, and never printed again while they are unchanged. This removes the defect where almost any terminal action re-prints the status message.

2. `20261203120319_confine-in-place-redrawing-to-the-line-b` Confine in-place redrawing to the line being edited
   - repo: code
   - spec: `docs/program/specs/20261203120319_confine-in-place-redrawing-to-the-line-b.md`
   - summary: The only part of the screen the client rewrites is the prompt line the owner is composing; every row already written above it is written once and stays. Early output therefore remains in the terminal's own scrollback and a selection made over it survives, so the selected text can be copied. This removes the defect where a mouse selection disappears immediately.

3. `20261203120319_echo-typed-characters-immediately` Echo typed characters immediately
   - repo: code
   - spec: `docs/program/specs/20261203120319_echo-typed-characters-immediately.md`
   - summary: Each typed character appears at once, independent of engine work, of an answer that is arriving and of any state the session reads, and the session asks the engine nothing while the owner is idle. This removes the visible delay of about half a second between a key and the character on screen.

4. `20261203120319_draw-answers-as-the-constructs-they-are-` Draw answers as the constructs they are written with
   - repo: code
   - spec: `docs/program/specs/20261203120319_draw-answers-as-the-constructs-they-are-.md`
   - summary: In the terminal, an answer is drawn as the constructs it uses at the current width — headings, lists, emphasis, inline code, quotes, rules, tables, fenced code with its language and file-change diffs with their added and removed lines — while it arrives, after it settles, and when the conversation is continued. This is needed because the terminal surface currently presents an answer's markup as plain text.

5. `20261203120319_gate-the-client-on-a-real-terminal-end-t` Gate the client on a real-terminal end-to-end run
   - repo: main
   - spec: `docs/program/specs/20261203120319_gate-the-client-on-a-real-terminal-end-t.md`
   - summary: The project's end-to-end run launches the real client, as installed, inside a container in a real interactive terminal and drives it with real keystrokes and real terminal events through typing a message, entering a command, scrolling, selecting and copying, an answer in each format, a long answer, multi-line input and a continued session, failing whenever one of these behaviours regresses; the environment contract declares this run as the client's end-to-end verification. This is the proof the owner asked for, and it cannot be satisfied by a stub, a recorded transcript or simulated input.

