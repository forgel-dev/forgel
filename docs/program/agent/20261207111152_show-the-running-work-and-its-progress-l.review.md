# Task Review: Show the running work and its progress live in the client

- Task: `20261207111152_show-the-running-work-and-its-progress-l`
- Project: `forgel-1d2bf685`
- Verdict: **FAIL**
- Finished: 2026-12-09T00:45:40+00:00

## Summary

The added live-progress scenario is a genuine, well-formed real-terminal proof: it starts the client installed by the real install.sh on a pseudo-terminal, sends work, watches the working-state section name the running task and the running release stage while the request is still open, checks the section stays in place at its two-row size with the journal above untouched, verifies that page-up/page-down during work write nothing, that characters typed while work runs stay in the input line, and that the section settles on the completed, interrupted and failed outcomes. However, the very same attributed change also adds a full scenario (`test_the_caret_walks_the_rows_a_long_message_is_drawn_in` with its helpers `caret_place`, `resize`, `drawn_window`, `window_rows`, `message_rows`, `wait_for_caret`) that drives and asserts keyboard caret navigation over long wrapped input lines — behaviour the specification lists as an explicit non-goal belonging to another part of the same client work, and which the spec's Risk section states this task does not own. The module docstring is rewritten to claim that coverage as part of the whole-session proof, and the module's stated 'one continuous session' premise no longer matches the three separate scenarios in the file. The scoped-out verification also duplicates what the caret task's own tests cover, so the release audit would fail for behaviour this task does not own.

## Requirements

- The client's real-terminal verification drives the installed client in a real terminal session, sends work, observes the working-state section change while the work runs and settle when it ends, and fails when the running work is not shown or stops moving (FR-11, AC-4).: pass — `test_the_running_work_and_its_progress_are_shown_live` starts the installed `forgel-code` on a real pseudo-terminal, asserts the section says `release stage: audit` while the engine's open marker still exists, follows it to `finalize` and `publish`, follows the task work from `a-1` to `a-3`, and each step fails through `wait_for_section` when the section stops naming the running work or stops moving.
- The verification stands no stub, fake screen, recorded transcript or simulated input for the real terminal session (FR-12, AC-4).: pass — The client is the copy installed by the real installer, started by name in an unrelated working place on a pty; keys and observed output are real terminal input/output. The engine is the project's recorded-contract stand-in already used by the whole-session proof, not a substitute for the terminal or for the client's screen.
- The terminal behaviours required before this change (no reprinted status line, surviving selection, immediate keystrokes) remain covered while work runs (FR-8, FR-9, FR-10, AC-3).: pass — Scrolling with page keys during running work is asserted to write nothing to the terminal, and characters typed while the request is open are kept in the input line and survive later progress updates. Selection/copy and window resize during running work are not newly exercised by this scenario, but the section-vs-journal comparison and the existing redraw/selection coverage in the same suite keep them in force.
- Progress replaces the section's content in place, stays in the same place and never exceeds its compact two-row size (FR-4, AC-1).: pass — `assert_compact` bounds the section, replaced stage names are asserted absent from the later screens, and the journal rows above the input frame are compared equal across release and task movement. `assert_compact` only counts rows that start with a known prefix, which is a weaker guard than a strict row count, but it does catch appended progress.
- Failure is shown as failed and interruption as interrupted, never as finished or still running, and the completed result is readable as before (FR-6, FR-7, AC-2).: pass — The scenario asserts `interrupted: a-1 acme entry point` with `in progress:` gone, `failed: a-1 acme entry point` with the engine's failure text, and the release answer `The release is published.` with the stage gone from the section.
- The change stays inside this task's scope and respects the stated non-goals, in particular keyboard navigation of the caret across long wrapped input lines, which belongs to a separate part of the client work.: fail — The attributed change adds `test_the_caret_walks_the_rows_a_long_message_is_drawn_in` and its helpers, which drive Up/Down over the rows a long message is drawn in, edit past the wrap, and re-check at a second window width — exactly the excluded behaviour. The spec's Risk section states this task does not own that behaviour, and the tests for it already exist for the task that does.
- The description of the verification matches what it does (documentation accuracy, D-106/D-109: text is judged by reading it).: fail — The module docstring is extended to claim the proof covers `the caret over a long message`, and still opens with 'One continuous session covers every owner-visible behaviour', while the file now holds three separate sessions and one of them exercises behaviour outside this task.

## Blocking

- The attributed change adds a real-terminal scenario for keyboard caret navigation over long wrapped input lines (`test_the_caret_walks_the_rows_a_long_message_is_drawn_in` plus `caret_place`, `resize`, `drawn_window`, `window_rows`, `message_rows`, `wait_for_caret`, `UP`/`DOWN`/`LEFT`), which the task contract and the specification list as an explicit non-goal owned by a separate part of the same client work; the release docstring is rewritten to claim that out-of-scope coverage.

## Test Removals

- none


