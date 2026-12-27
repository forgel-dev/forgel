# Plan: Typing letters in the Forgel Code input window is laggy again — the delay regressed and returned. Find the root cause and fix it so that a typed character appears in the input window with a delay of no more than 100 milliseconds. The fix must be covered by end-to-end verification in a real terminal that measures the typing latency and fails on regression, so this performance problem cannot come back. Previously delivered real-terminal requirements remain in force.

- Plan: `20261227142142_typing-letters-in-the-forgel-code-input-`
- Project: `forgel-1d2bf685`
- Created: 2026-12-27T14:32:32+00:00
- Tasks: 2

## Notes

Owner decisions on your questions (binding):
{
  "question": "q-f651bc460810",
  "agent": "planner",
  "prompt": "By what signals should the selection agent judge the three ranking criteria — dependency, direct continuation of the previous work, and importance of the affected functionality — when several candidates exist?",
  "multi_select": false,
  "declined": false,
  "choices": [
    {
      "label": "Only what is already recorded (fall back when unrecorded)",
      "description": "The criteria use only the dependencies, continuation and importance information that releases and roadmap entries already carry. A criterion that cannot be evaluated from that recorded information does not decide, and the next criterion in the order decides; if none applies, the existing queue order decides."
    }
  ],
  "text": "",
  "own_text": false
}

For every ambiguity these answers settle, cite the recorded question and the owner's own recorded answer in the plan notes; never present such a resolution as your own assumption. Do not ask these questions again.

This release targets one measured outcome: a character typed in the Forgel Code input window is displayed within 100 ms, proven in the real terminal and guarded against regression. The request states the bound and the verification requirement explicitly, so no owner question is needed; the only recorded owner answer relevant to planning (q-f651bc460810, on next-release selection signals) does not bear on this release and is not used.

Inspection showed the input echo, the background state reads and the screen repaint all live in the client repository `code` (`forgel_code/interactive.py`: main key loop, paint under a lock, background state-reader threads sharing the same paint path), while the real-terminal end-to-end suite lives in `main` (`tests/e2e/run_client_terminal_e2e.py` and `tests/e2e/terminal_driver.py`, where the existing typing scenario measures a first and last character against a 300 ms bound). The work therefore splits into one cohesive change in `code` and one in `main`, in that order: the client fix makes the bound achievable, and the real-terminal measurement raises the existing gate to the required 100 ms so the regression cannot silently return. The engine needs no change unless the root cause proves otherwise; the client can always keep input echo independent of background reads and repaints, so each task stays within one repository. Previously delivered real-terminal requirements (clean redraw, scrollback and selection, resize without artefacts, limited startup history, Enter to send, no stubbed input) remain in force inside both tasks.

## Release review findings

task 0 [defect]: The task changes behaviour covered by a declared end-to-end scenario but declares an empty end-to-end list. Its 'End-to-end scope' says: 'none: proven by unit tests only.', and its assumption says 'the real-terminal gate that measures the same bound end to end belongs to the engine side and is delivered by its own piece of work, so this task declares no end-to-end scenario and is proven by the client's own tests.' The binding end-to-end declaration rule states that a task that changes behaviour covered by a declared command/scenario must name exactly that command and, inside it, only the scenarios it affects; only a task that does not touch that surface may declare an empty list. Task 0 changes the keystroke-to-display behaviour of the input window, which is exactly what the declared real-terminal client gate scenario 'typing' covers (the plan notes themselves record that this scenario measures typing latency in the real terminal). Correction: declare in the task's end-to-end list the declared client terminal gate command (python3 -m forgel.test_wrapper --adapter forgel-e2e -- env PYTHONPATH=src python tests/e2e/run_client_terminal_e2e.py) with the scenario 'typing' only, and drop the assumption that this client-side change is proven by unit tests alone; the tightening of the bound itself remains task 1's work.

## Release review

The release review found the set sufficient. Covered requirements: 5.

## Repositories

- none

## Backlog

1. `20261227143232_remove-the-returned-typing-delay-in-the-` Remove the returned typing delay in the Forgel Code input window
   - repo: code
   - spec: `docs/program/specs/20261227143232_remove-the-returned-typing-delay-in-the-.md`
   - summary: Find the root cause of the returned input lag and make a character typed at the prompt appear in the input window within 100 milliseconds in every session state: idle, while a reply is streaming, while live work events and engine state reads run in the background, and with a long transcript or many rows on the screen. Input echo must never wait on background repaints, background state reads or transcript-size-dependent rendering. All previously delivered terminal behaviour stays intact (clean redraw, preserved scrollback and selection, resize without artefacts, limited startup history, Enter to send, slash suggestions, questions). Unit tests prove the bounded, non-blocking input path and fail when a keystroke waits on background work.

2. `20261227143232_measure-forgel-code-typing-latency-in-th` Measure Forgel Code typing latency in the real terminal and fail on regression
   - repo: main
   - spec: `docs/program/specs/20261227143232_measure-forgel-code-typing-latency-in-th.md`
   - summary: Extend the declared real-terminal end-to-end verification so it measures, in a real terminal session of the real client on the full local stack (installed client, installed engine, running daemon), the time between a synthesized keystroke and the character appearing on the terminal screen, and fails with the measured value when that time exceeds 100 milliseconds — replacing the looser existing typing bound. The measurement covers typing while the session is idle, while a reply streams and while live work events arrive with a populated session on screen, keeps measurement overhead out of the measured latency by construction, and stays deterministic with state fully reset between scenarios. Unit tests cover the measurement and bound logic; the real-terminal run is the regression gate.

