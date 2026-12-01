# Task Review: Release audit: The owner cannot rely on the delivered client to show a streaming answer, accept

- Task: `20261201204857_release-audit-the-owner-cannot-rely-on-t`
- Project: `forgel-1d2bf685`
- Verdict: **PASS**
- Finished: 2026-12-01T21:13:56+00:00

## Summary

The attributed change is a documentation-and-verification contribution: it records the missing release-audit behaviour (a change left undecided across a session restart) in the delivery evidence, adds the required statement of what the engine-side run proves and what remains the separate client's own proof, updates the results summary and the closed-difference notes, extends the behaviour specification with the interactive-session area, updates the e2e README, and extends the real one-continuous-session gate that the project's own e2e command runs. The recorded evidence gives exactly one bounded observation per demonstrated behaviour, the new rows (undecided change offered again after restart, an earlier decision reporting its recorded outcome, a message held by an outstanding decision) align with the extended session scenario described in the driver and README, the turn counts and outcome sequence are internally consistent with a single extended run, and the reconciled wording no longer claims a single-block answer or an exact cut point that the run cannot fix. The script-facing surface is untouched, no test was removed or weakened, and the environment gate passes per QA. No unrelated, temporary or generated file is part of the attributed commit; the modified program-tasks JSON and the untracked agent/QA artifacts in the worktree are runtime bookkeeping, not product files of this task.

## Requirements

- FR-1/AC-1: the answer reaches the reader in readable pieces while the request is in progress, more than one piece before the request's outcome: pass — The recorded evidence keeps the bounded observation that the answer was read in pieces before its outcome, and the session gate in tests/e2e/run_session_e2e.py exercises it as part of the project's own e2e command.
- FR-2/AC-2: a message sent during a run is its own request, answered after that request's outcome, with text exactly as sent: pass — Evidence row retained: the message was accepted during the first answer, its first work came after that answer's outcome, and it produced its own unchanged answer; the long multi-line request and the read-back wording cover exactness.
- FR-3/AC-3: an interrupted answer is marked interrupted, keeps its delivered part, and the session stays usable: pass — Evidence row updated to a bounded, non-volatile observation (interrupted partway through a 15,625-character answer; delivered part kept and marked; next request answered); the removed exact cut point is implementation volatility, not a weakened bound.
- FR-4/AC-4: actions appear in order with their target and state, failed actions give their reason: pass — Rows for running/completed/failed actions with their targets and the failing action's reason are retained and covered by the gate.
- FR-5/AC-5: a file-changing request writes nothing before a decision and states one proposal per file with added and removed lines: pass — Rows retained, and the new undecided-change row adds that no file existed on disk while the proposal waited.
- FR-6/AC-6: confirming applies exactly the shown content, rejecting applies nothing, and the outcome names each change with its decision: pass — Rows retained for the two proposals of one answer (one accepted, one rejected) and for the completion naming both.
- FR-7/AC-7: an undecided change is offered again on reopening, a decided change reports its recorded outcome, and a message held by an outstanding decision is answered once settled: pass — This was the gap the audit named; three new bounded evidence rows record the reopened undecided docs/changes.md proposal, the repeated accepted decision reporting its outcome without reapplication, and the held message answered after settlement.
- FR-8/AC-8: reopening restores the dialog in order with the interrupted answer marked, and a new message continues in the same context: pass — Restart row updated to 19 restored turns with the interrupted answer still marked, plus the continuation row showing the earlier 22 turns carried and unchanged.
- FR-9/AC-9: a model failure keeps the session open, records the cause with that request's outcome, and states what happened and next step: pass — Failure row and its follow-up row retained, with the recorded run's refused request and the named unavailable/timeout/unreadable checks.
- FR-10/AC-10: one continuous session in a single run over a real project covering streaming with input, actions, a decided and a rejected change, an interruption, reopening and a model failure: pass — The run's outcome sequence now lists the reopened proposal and held message (r1..r11 with awaiting/completed pairs) and the driver docstring and README describe the same single extended run over a real project.
- FR-11/AC-11: the demonstration is exercised as part of the project's own verification and a missing behaviour fails it: pass — The gate is declared as an e2e command in environment.yaml, invoked and asserted green by tests/test_e2e.py, and QA records the environment e2e passing; the driver fails when any named check is missing.
- FR-12/AC-12: the recorded evidence names each demonstrated behaviour once with one bounded observation and no proof requires reading the whole change set: pass — Each behaviour has one row with a single concrete observation and no row defers proof to inspecting the change set.
- FR-13/AC-13: the behaviour statement, the evidence and the existing delivery audit agree and state what is proven here and what remains the client's own proof: pass — A new paragraph states the engine-side proof (streaming with input, ordered actions, in-session decisions, interruption, reopened dialog with undecided change, model failure kept open) and expressly leaves the client's screen, keyboard handling, rendering, installer and release to the client project; the results summary and closed-difference note were reconciled with it.
- FR-14/AC-14: the script-facing parameterized command surface keeps its behaviour and the existing verification passes: pass — No change to the parameterized command surface appears in the attributed files, no test was removed or weakened, and QA reports the local and environment gates green.
- Documentation-only rules: the behaviour statement stays behavioural, free of volatile implementation detail and free of test-reading guards: pass — The added session section and audit text describe observable behaviour and outcomes; the removed exact interrupt offset is the volatile part, and no documentation check was introduced.
- Every file needed is present and no unrelated, temporary, debug or generated file is committed: pass — The four attributed files (the two behaviour documents, the e2e README and the session driver) form a coherent set; the modified program-tasks JSON and untracked agent/QA artifacts in the worktree are runtime bookkeeping outside the attributed commit.

## Blocking

- none

## Test Removals

- none


