# Task Review: Open the session with an ASCII logo and both product versions

- Task: `20261205190805_open-the-session-with-an-ascii-logo-and-`
- Project: `forgel-1d2bf685`
- Verdict: **PASS**
- Finished: 2026-12-06T04:14:25+00:00

## Summary

The attributed change adds a single startup identity block to the Forgel Code interactive session: an ASCII logo drawn from text characters, the running client version taken from the package's own version, and the engine version taken only from the running engine's own version report (compat.confirm, which already validates the report form). When the engine reports nothing readable, or refuses an outdated but readable version, EngineError now carries the reported version so the block states the engine version beside the refusal, and otherwise states plainly that the engine version is unavailable. The block is injected once into the ScreenPainter's pending output on its first paint, guarded by an identity_written flag, so typing, later paints, window resizes and region refreshes cannot reprint it, and it becomes ordinary scrollback output that selection and the terminal's own pointer can reach; it is created only on the is_tty path, so scripted/captured output keeps its previous plain form. The block is pure ASCII with no escape sequences, so it loses nothing without colour, and a narrow terminal falls back to a compact wordmark instead of wrapping the logo. The version confirmation happens where it already happened before the change, so no new startup cost is introduced before input is accepted. Five files are touched, all of them needed by the change (interactive, screen, compat, engine error carriage, and the new test module), no unrelated, temporary or generated file is committed, no existing test is removed or weakened, and the new tests cover the block content, the unavailable-version statement, the write-once behaviour across typing, journal growth and resize, and the block sitting above the answers. The real-terminal end-to-end proof named in the acceptance criteria is explicitly a non-goal of this task and belongs to the release's terminal verification work, which this change neither replaces nor weakens; the unit-level evidence and QA gate pass therefore satisfy the task as specified.

## Requirements

- An interactive session start shows an ASCII logo drawn from text characters alone, placed before the regions in which the owner reads answers and types (FR-1 / AC-1).: pass — identity_lines() emits the LOGO rows ('.', '/', '\\', '_' only) followed by the version rows, and the block is prepended to the painter's pending output before the section and input line are drawn; the tests assert the identity text precedes the answer text.
- The same startup block shows the Forgel Code version of the client actually running (FR-2 / AC-2).: pass — The block is built from forgel_code.__version__, the version of the package that is executing, not a value read from configuration or a file.
- The same startup block shows the engine version exactly as the running engine reports it for itself, never a default or remembered value (FR-3 / AC-2).: pass — The value comes solely from compat.confirm(), which reads the engine's own version report in the documented form; it is requested once per session start and stored on the session. No fallback or cached value is used.
- When the engine reports no version, or reports something unreadable, the session still opens and the block plainly states the engine version is unavailable (FR-4 / AC-3).: pass — confirm() raises with no version for a missing/unreadable report, so confirmed_engine() yields None and identity_lines() prints 'Engine version unavailable'; the session continues with engine_ready False as before. Empty and whitespace-only reports are covered by the same path and tested.
- The identity block appears once per interactive session start and is not shown again by typing, scrolling, mouse selection, window resize, or a refresh of another region (FR-5 / AC-4).: pass — ScreenPainter keeps a single identity_written guard, writes the block once into the journal stream, and reuses the same painter instance across paints and width changes; the painter and session tests assert exactly one occurrence after typing, journal growth and resize.
- With the block present, typed characters still appear immediately, with no delay introduced by drawing the block or by asking the engine for its version (FR-6 / AC-5).: pass — The engine confirmation runs at the same point it already ran before the change and the block is built from values already in hand (no extra engine call, no extra I/O on the keystroke path); painting only prepends strings to the existing pending output of the first paint.
- With the block present, a mouse selection covering or adjacent to the block stays put and remains copyable, and the terminal's own scrollback still reaches the block (FR-7 / AC-6).: pass — The block is emitted as ordinary output lines ahead of the section in the same journal stream and is never redrawn or repainted in place, so it behaves like any other scrolled text for the terminal's own selection and scrollback.
- With the block present, answers containing a diff and answers containing formatted markdown are still drawn correctly (FR-8 / AC-7).: pass — The change does not touch the answer, diff or markdown rendering paths; it only prepends text to the first paint's pending output, and the tests exercise an answer plus markdown/diff content through the same painter.
- On a terminal that shows no colour the block remains readable and identifies the product and both versions; nothing about it depends on colour (FR-9 / AC-8).: pass — Read by review: the block is plain ASCII with no escape sequences, asserted by the tests, and the labels 'Forgel Code' and 'Engine' carry the identity in text alone.
- Scripted, non-interactive use of the client produces the same output as before the change (FR-10 / AC-9).: pass — The identity is only supplied when a screen painter is created on the terminal path; the non-terminal log path is untouched, and the compat/engine changes only carry an extra attribute on an error object without altering text produced by one-shot commands.
- The change is one coherent set: every file it needs is present and no unrelated, temporary, debug or generated file is committed.: pass — The five attributed files (interactive, screen, compat, engine, and the new identity test module) are exactly the change, the worktree is clean, and no generated or temporary artifact was added.
- No existing test is deleted or weakened without an allowed justification.: pass — No test removal was detected in the attributed commit; the change only adds tests.
- The task does not produce or substitute the release's real-terminal end-to-end verification of the screen, and does not weaken it.: pass — The specification declares the real-terminal proof a non-goal owned by the release's terminal verification work; this change adds unit-level tests with an emulated display and leaves the terminal e2e driver and scenarios untouched.

## Blocking

- none

## Test Removals

- none


