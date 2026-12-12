# Task Review: Keep the owner's accept and send-back decisions working from the client

- Task: `20261212092853_keep-the-owner-s-accept-and-send-back-de`
- Project: `forgel-1d2bf685`
- Verdict: **PASS**
- Finished: 2026-12-12T14:39:35+00:00

## Summary

The attributed change adds the two missing engine task-decision actions to the machine-readable client surface: `task accept` now records the owner's confirmation on an already-finished task without touching its status, finish time or state history and without adding an acceptance stage, and `task reject` sends a task back to implementation carrying the stated reason as its feedback, both returning a normal task envelope instead of an unknown/invalid-request answer. Localized messages were added in both locales, unit tests cover accept, send-back and the missing-reason refusal, and the real-terminal end-to-end run gained two named scenarios (`task_accept`, `task_send_back`) driven through the installed client against the real engine, declared in the environment's scenario list; the tests/e2e README describes the new steps correctly. No stub or simulated input replaces the real client run, no test was deleted or weakened, the change stays engine-side (no client-repository edit, no decision logic in the client), and the attributed files are all needed by the change. The QA gate and the task test command passed, so the deterministic checks are satisfied. Non-blocking observations: `confirm_complete` overlaps with the existing `accept_task` done-branch and refuses accept for a task that is not yet done with a raw English error, which is a defined refusal rather than an unknown request and is outside the specified finished-task scope; the missing-reason message exposes the `--notes` flag, which is a wording preference, not a requirement breach.

## Requirements

- Accepting a task through the client is a supported engine task decision that returns a reported outcome and is never reported as an unknown or unsupported request. (FR-1, AC-1): pass — `task accept` was added to the client parser and dispatched to a defined handler that returns a normal `kind: task` envelope; a finished task yields ok:true, other states yield a defined error envelope, never an invalid/unknown-choice report.
- Sending a task back with a stated reason through the client is a supported engine task decision that returns a reported outcome and is never reported as an unknown or unsupported request. (FR-2, AC-2): pass — `task reject --notes ...` is accepted by the parser and returns a defined task envelope reporting the return and the reason; the reason is required and its absence yields a defined error instead of an unknown-request answer.
- Accepting a finished task reports it complete, records the owner's confirmation, keeps the finished state unchanged and introduces no acceptance stage. (FR-3, AC-3): pass — The new path requires status done, stores the confirmation in the task result, reports that the task is complete, and the added unit test asserts status, finished_at and state_history are unchanged; no new status or gate is introduced.
- Sending a task back with a stated reason returns it to implementation and the stated reason is carried and readable afterwards as the reason for the return. (FR-4, AC-4): pass — The send-back path reworks the task (status back to pending, stage developer) and records the stated reason in the task's feedback; the unit test asserts both the state change and the readable reason, and the terminal scenario reads the stored reason afterwards.
- The client stays a thin UI over the engine: no task decisions implemented in the client and no client-repository modification.: pass — All logic is in the engine repository; the client command surface only forwards to the engine handler, and no code-repository files are touched.
- Real end-to-end verification through the real installed client in a real terminal, for each of the two decisions, declared as named scenarios.: pass — Two named scenarios `task_accept` and `task_send_back` were added to the environment's scenario list and to the real-terminal client run, which drives the installed client against the real engine and checks the terminal output plus the engine's stored task; no stub or simulated input replaces the run, and the QA gate passed.
- No weakened or deleted tests; new behaviour is covered by tests.: pass — No removals were detected; the diff only adds tests (accept success, accept refused on unfinished work, send-back with reason, send-back without reason).
- Every needed file is present, internally consistent, and unrelated, temporary, debug or generated files are excluded; documentation is text and no test reads documentation.: pass — The attributed files (parser, client CLI, locales, review helper, unit tests, terminal e2e and its README, environment scenario list) all belong to the change; the README addition is documentation read by review, and no test asserts on documentation text.

## Blocking

- none

## Test Removals

- none


