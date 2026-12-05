# Task Review: Release audit: A user who opens the detailed view of tool activity or edits input in a real ter

- Task: `20261204170825_release-audit-a-user-who-opens-the-detai`
- Project: `forgel-1d2bf685`
- Verdict: **PASS**
- Finished: 2026-12-05T15:02:57+00:00

## Summary

The attributed change extends the existing real-terminal end-to-end driver with two new reported capability steps — the detailed view of the agent's activity (compact entry, Ctrl+O expansion showing the whole target under the client's own label, return to the ordinary view, and a following turn proving the session is still usable) and in-place editing of the composed text (caret moved inside a line with characters inserted and removed, and a multi-line message edited on more than one line, each judged on what the engine actually received) — and adds the engine-side step reporting (`StepEvents` in `src/forgel/client_cli.py`) that lets the client draw the live tool activity those steps read back from the real xterm screen. Keystrokes remain real terminal events through Xvfb/xterm, nothing is stubbed but the external model answer, a red step still makes the gate red, and no existing step or test was removed or weakened (the diff only renumbers comments and adds steps). `tests/e2e/README.md` and the driver docstring were updated as text to describe the new steps accurately. The stray `tmp/engine-final/pyproject.toml` path is not present in the repository tree and sits under the already committed `/tmp/` ignore rule, so nothing unrelated is committed. The declared environment checks, including the real-terminal e2e, pass.

## Requirements

- The verification opens the detailed view of the agent's activity during a real-terminal session and judges from the screen that it appeared and carried the session's activity.: pass — `Steps.details` drives the activity request, waits for the compact `read_file` entry, presses Ctrl+O and judges the expanded screen for the client's whole-target label plus the full target path wrapped across rows.
- After reading the detailed view the verification returns to the ordinary view and continues the session, judging that conversation and prompt are still present.: pass — A second Ctrl+O, then a further turn whose answer and compact entry are required alongside the earlier activity and the prompt; the step is recorded with its evidence.
- Opening the detailed view is reported as its own step with expected outcome and screen evidence, and fails the run when the view does not appear or respond.: pass — The expansion is recorded via `_add` with the label, path and a screen tail as evidence; a view that does not expand times out and reddens the gate, and the steps are enumerated in the driver docstring and `tests/e2e/README.md`.
- The verification edits the text being composed before sending: caret moved inside the line, characters inserted and removed at the caret, then the edited text sent.: pass — `Steps.edit_line` walks the caret back inside `Describe the the fixture briefly.`, removes the repeat and inserts the missing word at the same caret position before sending.
- The verification judges that the text sent arrived exactly as edited and reports this as its own step with expected and observed outcome.: pass — The edited sentence must be the key the scripted model service answers, so a wrong, lost or duplicated character yields no reply and a red step; the step records the expected sentence and the observed screen.
- Editing the composed text is a failing step when an edit does not take effect, the caret lands wrong, or what arrived differs from the screen.: pass — Any of those conditions breaks the exact-match wait and the recorded check, which makes the run fail rather than pass.
- The verification edits a multi-line message before sending — caret moved between its lines and text changed on more than one line — and judges that the whole edited message arrived in order with its line breaks.: pass — `MULTI_COMPOSED` is edited to `MULTI_EDITED` on more than one line and only that exact multi-line string is answered, so the arrival is judged whole and in order.
- Every capability the client offers in a session has at least one reported step of this real-terminal verification.: pass — The scenario's step list now covers the prior capabilities plus the detailed view and in-place editing; `tests/e2e/README.md` enumerates the full set and the driver docstring matches it.
- A step that cannot be exercised is reported as a failure and is never silently skipped; one failing step fails the whole run.: pass — Steps are recorded through `gate_report.add` (PASS/FAIL printed immediately) and the gate keeps its documented 'one red step makes the gate red' behaviour; no skip path was added.
- Both capabilities are exercised through the installed, versioned client in a real terminal session, with input delivered as the terminal's own events and no stand-in screen or recorded transcript.: pass — The driver still launches the client installed into the run's own virtual environment on Xvfb + xterm, sends keys as real X events and reads the screen back through the terminal's own selection; only the external model answer comes from the file bridge.
- Every step and check the run performed before this task stays present and unweakened, and the whole run still succeeds on a correct client.: pass — The diff only renumbers section comments and adds steps and constants; no existing assertion, wait or evidence was removed or loosened, no test was deleted, and the declared environment e2e runs passed.
- AC-3 / AC-5: with the detailed view or in-place editing made ineffective, the run fails and names that step instead of reporting success.: pass — Review of the recorded step behaviour: an unresponsive view or an edit that does not land produces no matching screen or no engine reply, so the step is recorded FAIL with its expected and observed evidence and the gate exits non-zero.
- AC-7 / AC-9: the run's report lists every session capability step by step with expected outcome and evidence, and the whole run still succeeds on a correct client.: pass — Each added step is printed with its name, verdict and a screen/answer excerpt; the driver docstring and `tests/e2e/README.md` list the complete capability set, and the passing real-terminal e2e confirms the run still succeeds.

## Blocking

- none

## Test Removals

- none


