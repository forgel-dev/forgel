# Plan: Make the Forgel Code terminal client choose its active project automatically from the working folder or inherit the engine's current project, show live progress of the running task or release while work happens, and make Up/Down navigation reach the ends of long wrapped input lines

- Plan: `20261207103924_make-the-forgel-code-terminal-client-cho`
- Project: `forgel-1d2bf685`
- Created: 2026-12-07T11:11:52+00:00
- Tasks: 6

## Notes

Product intent:
Forgel Code should feel like a normal session in the right project without any manual selection: the folder decides, and when the folder decides nothing the engine's own current project is used. While work runs, the owner must see it progressing rather than a silent wait. Navigating input with the keyboard must behave like a normal text editor, including on long, wrapped lines.

User experience:
The owner opens the client in a folder inside a repository that belongs to a project and the header already shows that project as active, with its task list and work state. The owner opens the client elsewhere and the client shows the project the engine is working on. The owner sends a task and watches its progress appear and update while the engine works, instead of an empty screen. The owner types a long message that wraps over several rows and moves with Up and Down through the whole text — reaching the end of the last, wrapped row with Down and the beginning of the first with Up — instead of being stuck on the visible fragment.

Roadmap:
- Active project resolved automatically from the startup folder when that folder lies inside a repository attached to a project
- Active project inherited from the project the engine is currently working on when the startup folder lies in no attached repository
- Live, updating progress of the current task and release shown while the engine works
- Keyboard up/down navigation across wrapped long lines, including reaching the end of the last line and the start of the first
- Real-terminal verification of all four behaviours, failing when any of them regresses



## Release review findings

task 1 [completeness]: Task 1 is a multi-part request packed into one task: its scope bundles four independent behaviours — 'Active project resolved from the startup folder…', 'Active project inherited…', 'Live, updating display of the current task or release stage while the engine works', 'Keyboard Up/Down navigation across the visible rows of a wrapped long input', 'Extension of the client's real-terminal verification…' — and its requirements restate the behaviour that tasks 3 ('Show the running work and its progress live in the client') and 4 ('Move the caret across wrapped long lines with Up and Down') already own: 'After the owner sends work to the engine, the client displays the state of that work and keeps updating it while the engine works' and 'Up and Down move the cursor between the visible rows of a multi-row input, including the rows produced by one long line wrapping.' Its outcome even claims 'The client's real-terminal verification covers all of this and fails when any of it regresses.' The specification must be narrowed to automatic project resolution only (folder, inheritance, none, how the project was determined, single-project session, explicit switch override), leaving the live-progress display to task 3 and the wrapped-line navigation to task 4, so the two owners of the same client behaviour do not conflict.; task 1 [contradiction]: Two tasks own the same real-terminal verification of the same behaviours. Task 1 requires 'The client's real-terminal verification exercises the real client in a real terminal session for the automatic project resolution (from the folder, inherited from the engine, and none), the live progress of work in flight, and the long-line keyboard navigation' and 'That verification fails when any of those behaviours regresses', while task 5 is the task titled 'Prove all four behaviours in a real terminal session'. The same end-to-end proof cannot be delivered and maintained by two tasks in repository `code`; the verification requirements must live in exactly one task, with the other tasks only fixing the behaviour it exercises.

## Release review findings

task 1 [completeness]: Task 1 bundles independent behaviours into one task and duplicates the ownership of tasks 3 and 4: its Scope lists 'Active project resolved from the startup folder…', 'Active project inherited…', 'Live, updating display of the current task or release stage while the engine works', 'Keyboard Up/Down navigation across the visible rows of a wrapped long input' and 'Extension of the client's real-terminal verification…', while its Requirements repeat task 3's 'After the owner sends work to the engine, the client displays the state of that work and keeps updating it while the engine works…' and task 4's 'Up and Down move the cursor between the visible rows of a multi-row input, including the rows produced by one long line wrapping.' Its Outcome also claims 'The client's real-terminal verification covers all of this and fails when any of it regresses.' Narrow task 1 to automatic active-project resolution only (folder rule, engine inheritance, plain none, how the project was determined, single-project session, explicit switch override) and leave live-progress display to task 3 and wrapped-line navigation to task 4.; task 1 [contradiction]: Two tasks own the same real-terminal verification of the same behaviours in repository `code`. Task 1 requires 'The client's real-terminal verification exercises the real client in a real terminal session for the automatic project resolution (from the folder, inherited from the engine, and none), the live progress of work in flight, and the long-line keyboard navigation' and 'That verification fails when any of those behaviours regresses', while task 5 'Prove all four behaviours in a real terminal session' owns the same end-to-end proof. The verification requirements must live in exactly one task (task 5), with the other tasks only fixing the behaviour it exercises.

## Release review findings

task 2 [defect]: The specification is corrupted and unusable: after a normal Summary/Problem/Outcome it repeats 'Product intent' twice verbatim, then stacks 'Scope:' blocks repeatedly with only 'Written documentation' as their content, lists 'Stated in scope: mention of the engine's task and release commands as the paths that produce it' as a scope item (a statement about the document, not user-observable behaviour), and its 'Requirements:' section consists of eight '- unknown' entries followed by '- repeated'. There are no acceptance criteria, non-goals, constraints or end-to-end declaration at all, so the engine-side streaming behaviour this task must deliver cannot be implemented or verified from this text. The writer must rewrite the specification with concrete, observable requirements (progress of the running task and, during a release, its current release stage; events arriving while the work runs; existing final answers unchanged) and real acceptance criteria.; task 3 [defect]: The specification is corrupted and incomplete: it repeats 'Scope:' blocks and ends its Non-goals with leaked drafting text — 'Note: the automated acceptance for "task 3" is that the engine-side streamed progress requirements are covered by "Requirement: The ..." — actually no.' — and contains no Requirements and no Acceptance section at all, so the client's live-progress display cannot be implemented or verified from this document. The writer must rewrite it with concrete requirements (the client shows and keeps updating the current task's progress and the current release stage while the engine works, and settles back to its normal state with the completed result when the work ends) and matching acceptance criteria.; task 4 [defect]: The specification stops after its Non-goals, which contain leaked drafting text — 'Note: this task's acceptance is judged by reading — no.' and 'Missing polish or a simpler alternative' — and it contains no Requirements and no Acceptance section, so the wrapped-line Up/Down behaviour cannot be implemented or verified from this document. The writer must rewrite it with concrete requirements (Up/Down move the caret between the visual rows produced by wrapping, Down on the last row reaches the end of the text, Up on the first row reaches its beginning) and matching acceptance criteria.; task 5 [defect]: The specification is corrupted and carries no verification requirements: its Scope reads 'Extension of the client's real-terminal verification with the four scenarios above' and is then followed by nine repeated entries of '- Written documentation', and the document contains no Requirements, no Acceptance and no declaration of the end-to-end command and named scenarios. As written, nothing requires the four new scenarios (project from the folder, project inherited from the engine, live progress of running work, Up/Down across wrapped long lines) or the previously delivered scenarios (repeated status output, a vanishing selection, a delayed keystroke) to be exercised in a real terminal or to fail on regression, so this task can pass while the owner's binding real-terminal verification requirement (D-019, D-020, D-041) remains unproven. The writer must rewrite it with the concrete scenarios, the real-terminal run that exercises them and acceptance criteria that fail when any of them regresses.

## Release review findings

task 1 [coverage]: The recorded request's FR-3 — "When neither rule yields a project, the client states plainly that no project is active, as it does today" — is not carried into task 1's Requirements or Acceptance. Task 1's Outcome still promises "otherwise a plain statement that no project is active", but no requirement and no acceptance criterion covers that third outcome, so the client could start with no project resolved and show a wrong, stale or empty project with no statement and still pass the task. The writer must add a requirement for the no-project outcome and an acceptance criterion that judges it, matching the owner's statement.; task 1 [coverage]: The recorded request's FR-12 requires "How the project was determined (from the folder or inherited from the engine) is understandable to the owner from the client's own screen", but task 1's requirement narrows it to the folder case only: "When the project was determined from the folder, this is understandable from the client's screen." The inherited-from-the-engine case — one of the two determination paths the owner named — has no requirement and no acceptance criterion, so the owner cannot tell an inherited project from a folder-derived one and the task still passes. The requirement must cover both determinations.

## Release review

The release review found the set sufficient. Covered requirements: 7.

## Repositories

- none

## Backlog

1. `20261207111152_report-the-active-project-and-the-projec` Report the active project and the project that owns a folder from the engine
   - repo: main
   - spec: `docs/program/specs/20261207111152_report-the-active-project-and-the-projec.md`
   - summary: The engine answers, in machine-readable form, which project currently has active work and which project a given directory belongs to when that directory lies inside a repository attached to a project. The client cannot decide its active project from a folder or inherit the engine's project before the engine can state both facts itself; today neither is exposed, so the client guesses and stays on its own default key. A folder inside no attached repository is reported as no match rather than as an error, so the caller can fall through to inheritance.

2. `20261207111152_resolve-the-client-s-active-project-auto` Resolve the client's active project automatically at startup
   - repo: code
   - spec: `docs/program/specs/20261207111152_resolve-the-client-s-active-project-auto.md`
   - summary: Forgel Code chooses its active project by itself when it starts: the working folder decides when it lies inside a repository attached to a project, and otherwise the client inherits the project the engine is currently working on. The resolved project is shown in the header and used by every command the session issues, so status, tasks, planning, decisions and free text all speak about the same project without the owner selecting one by hand; the explicit switch still overrides it for the rest of the session.

3. `20261207111152_stream-the-live-progress-of-the-running-` Stream the live progress of the running task and release from the engine
   - repo: main
   - spec: `docs/program/specs/20261207111152_stream-the-live-progress-of-the-running-.md`
   - summary: While a task or a release is being worked on, the engine reports its progress as ordered, updating events on its session stream — which stage the work is in, what it is doing, and when the task or release reaches its next state or finishes — instead of answering only when the whole job is done. Without this the client has nothing to show during the work, which is the reported symptom of a task being handed over and then silence.

4. `20261207111152_show-the-running-work-and-its-progress-l` Show the running work and its progress live in the client
   - repo: code
   - spec: `docs/program/specs/20261207111152_show-the-running-work-and-its-progress-l.md`
   - summary: The client follows the running work as it happens and updates its work state section in place: the current task or release, its stage and its change of state appear while the engine works, replacing the previous content instead of appending lines, and the section settles on the final outcome when the work ends. The owner sees work progressing rather than an empty screen after sending a task.

5. `20261207111152_move-the-caret-across-wrapped-long-lines` Move the caret across wrapped long lines with Up and Down
   - repo: code
   - spec: `docs/program/specs/20261207111152_move-the-caret-across-wrapped-long-lines.md`
   - summary: Up and Down move the caret through the whole composed text as the owner sees it: on a long message that wraps over several rows, Down from the last visible row reaches the end of the line instead of doing nothing, Up reaches the start of the first row, and the caret keeps its horizontal place while passing through the wrapped rows. Navigation uses the same wrap width the screen draws with, so no part of a long line becomes unreachable.

6. `20261207111152_prove-all-four-behaviours-in-a-real-term` Prove all four behaviours in a real terminal session
   - repo: main
   - spec: `docs/program/specs/20261207111152_prove-all-four-behaviours-in-a-real-term.md`
   - summary: The client's real-terminal end-to-end run drives the freshly started client in a real interactive terminal session against the real engine and covers the four behaviours together: starting in a repository attached to a project shows that project and starting elsewhere shows the engine's project, a sent task shows its progress updating while the engine works, and a long wrapped message is navigated to its end and back to its start with Up and Down. The run fails when any of the four regresses, so a client that silently loses live progress or traps the caret inside a wrapped line can never be released again.

