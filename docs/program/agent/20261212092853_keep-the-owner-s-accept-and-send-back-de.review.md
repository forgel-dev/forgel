# Task Review: Keep the owner's accept and send-back decisions working from the client

- Task: `20261212092853_keep-the-owner-s-accept-and-send-back-de`
- Project: `forgel-1d2bf685`
- Verdict: **FAIL**
- Finished: 2026-12-12T14:28:29+00:00

## Summary

The engine-side fix is coherent and correct for the four functional requirements: `task accept` and `task reject --notes` are now accepted parser actions, accept records the owner's confirmation on a finished task without touching its status, finished_at or state history and without opening any acceptance stage, and send-back returns the task to pending at the developer stage with the reason stored as readable feedback. Both locale files carry the new strings and the four new unit tests (accept of a finished task, accept of unfinished work, send-back with reason, send-back without reason) are added without removing or weakening anything. The gap is verification: the specification puts in scope, and its assumptions state, a real-terminal proof driven through the real installed client against the real engine that accept and send-back each yield a defined reported outcome and never an unknown-request report. The attributed commit touches no end-to-end driver, no terminal driver, no environment contract and no named terminal scenario, and the existing client terminal gate enumerates its steps without any accept or send-back step, so the exact regression this task fixes (the engine rejecting `task accept`/`task reject` as an invalid request) is not exercised through the real client on a real terminal anywhere. Per the project rules a skipped end-to-end check is never a pass.

## Requirements

- FR-1: Requesting through the client to accept a task is a supported engine task decision and is never reported as unknown or unsupported.: pass — `accept` is added to the parser's task action choices and dispatched in client_cli.task to confirm_complete, returning a `kind: task` envelope with the completion text; the unit test asserts ok=true, kind=task and the completion text.
- FR-2: Requesting through the client to send a task back with a stated reason is a supported engine task decision and is never reported as unknown or unsupported.: pass — `reject` is added to the parser choices and handled with rework_task using --notes; the unit test asserts ok=true, kind=task and the reason in the reported text.
- FR-3: Accepting a finished task reports it complete and records the owner's confirmation without an acceptance stage and without changing the finished state.: pass — confirm_complete refuses a non-done task, keeps status/finished_at/state_history untouched (asserted in the test) and only records an `acceptance` confirmation in the task result plus a ledger event; no new status or gate is introduced, consistent with D-120.
- FR-4: Sending back a task with a stated reason returns it to implementation and the reason stays readable as the reason for the return.: pass — rework_task sets the task back to pending with task_stage 'developer', clears finished_at and stores the stated reason in result feedback, and the reason is also included in the reported message; a missing reason is refused with a defined error instead of an unknown-request report.
- AC-1/AC-2: Accept and send-back outcomes are reported by the session and are never unknown-request or unsupported-request reports.: pass — Both actions now flow through the JSON envelope with ok/kind/text, and the failure paths return structured `kind: task` errors (unknown task, not complete, reason required) rather than usage/unknown-request reports.
- AC-3: Accepting a finished task leaves its finished state unchanged and introduces no acceptance stage.: pass — Status stays 'done', finished_at and state_history are unchanged in the test, and no new stage or state exists in the code path.
- AC-4: Sending back a task with a stated reason returns it to implementation and the reason is readable afterwards.: pass — Asserted: status pending, finished_at empty, stage developer, and result feedback containing the exact stated reason.
- Scope boundary: a real-terminal proof, driven through the real client against the real engine, that accept and send-back each yield a defined reported outcome and never an unknown-request report.: fail — The attributed commit changes no end-to-end driver, terminal driver or environment declaration, and the client terminal gate's documented step list contains no accept or send-back step; the specification's own assumption records that no existing scenario exercises accept or send-back, so the required real-terminal scenario set was never added.
- The real-terminal end-to-end run must fail on a regression of these two decisions (D-051, project end-to-end rules); a skipped e2e is not a pass.: fail — Nothing in the delivered change would turn red if the engine regressed to refusing `task accept`/`task reject`, because no real-client, real-engine scenario exercises those decisions.
- No acceptance state, acceptance gate or owner sign-off stage is introduced (D-120).: pass — The confirmation is recorded data on a finished task; review remains the last stage and the task state is untouched.
- The client stays a thin forwarding UI and the client repository is not modified (D-002, D-012).: pass — Only engine files under src/forgel plus tests/test_client.py are attributed; accept/rework still reach the engine as `task accept`/`task reject` through the existing client forwarding table.
- Tests are added, none removed or weakened.: pass — Four focused tests are added; no test removed or relaxed in the attributed commit.
- The change includes every file it needs and excludes unrelated, temporary, debug or generated files.: pass — Parser, command handler, task review helper and both locale files are included consistently; the working-tree control records and plan files are not part of the attributed commit.

## Blocking

- The in-scope real-terminal end-to-end proof for accept and send-back is missing: no terminal/end-to-end driver, named scenario or environment change exercises `task accept` or `task reject` through the real installed client against the real engine, so the regression this task fixes would not be caught and the required e2e evidence does not exist.

## Test Removals

- none


