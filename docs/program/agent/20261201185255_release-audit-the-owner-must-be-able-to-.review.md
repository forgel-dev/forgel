# Task Review: Release audit: The owner must be able to rely on the delivered session to stream answers, accep

- Task: `20261201185255_release-audit-the-owner-must-be-able-to-`
- Project: `forgel-1d2bf685`
- Verdict: **PASS**
- Finished: 2026-12-01T20:44:33+00:00

## Summary

The attributed change delivers the engine-side interactive-session loop and records bounded evidence for it. `src/forgel/live.py` streams answer text as ordered `text` pieces on the same stream as `step` (begin/finish/fail) events, separates the request outcome (completed/failed/interrupted/awaiting_confirmation) from the pieces, accepts a further message mid-answer and queues it, supports interruption that keeps and marks the partial answer, accepts messages unchanged with no length limit, raises one `proposal` per file with added/removed lines, records a per-change `decision` that applies once and reports repeats, persists the conversation across restarts, and turns provider/refusal/unreadable/timeout failures into a stated cause plus next step while keeping the session open. The behaviour is exercised in-suite (`tests/test_live.py`, `tests/test_proposed_changes.py`) and by one continuous offline end-to-end run (`tests/e2e/run_session_e2e.py`) that is wired into `environment.yaml` and asserted by `tests/test_e2e.py`; QA reports the local suite and all three declared e2e commands green. README, `docs/engine-behaviour.md` and `docs/engine-behaviour-audit.md` were updated consistently, with a bounded per-behaviour observation table that lets a reviewer decide in one pass. The one replaced test is justified and its named replacement is present in the change; no unrelated, temporary, debug or generated files, no secrets, and no weakened or deleted tests are present. Residual non-blocking observations: text pieces are released by fixed-size chunking of an answer the model returns whole (a design the spec's own risk note acknowledges and the contract acceptance does not forbid), and the e2e run demonstrates one failure mode of the four named in spec AC-11 while the other three are covered by the unit checks — the contract-level acceptance is disjunctive and is met.

## Requirements

- While work on a request is in progress, the answer is delivered in successive pieces before it is complete, and the finished answer contains everything delivered.: pass — `text` events are emitted in production order on the same stream as steps; `_pieces` chunks the answer and the whole answer stays retrievable. Covered by `tests/test_live.py` and recorded in the audit's section 6.
- The end of an answer is reported separately from its pieces.: pass — A distinct `outcome` event (`completed`/`failed`/`interrupted`) is emitted after the last piece; the audit records that no event of an answer follows its outcome.
- An answer in progress can be interrupted; delivery stops, the partial text stays readable and is marked interrupted, and the session stays ready.: pass — Interruption sets the request stop signal, keeps delivered text and marks the recorded answer interrupted; the e2e interrupts mid-answer and then answers a following request.
- A request submitted while an answer is in progress is accepted, kept and handled after that answer ends, in submission order.: pass — A message while a request runs is accepted into the same session and starts after that request's outcome; also held while a change decision is outstanding.
- A request is accepted without truncation or size limit; multi-line, large and long unbroken text reaches the work unchanged.: pass — No length check is applied; the e2e sends a several-thousand-character multi-line request and the audit records it reached the work and read back unaltered.
- Every action is reported at the moment it begins, in order, naming its target.: pass — `step` events carry `action`, `target` and `state=running` at start; the e2e observes `running` on the two targets in order.
- Each action's outcome is reported when it finishes — completed, failed or in progress.: pass — `step` events report `completed`/`failed` with a `detail` reason; the audit records completed vs failed for the two actions.
- A failed action does not end the session; the answer continues or the session states why it stopped and the next step.: pass — The failed action is reported and the answer completes; a request-level provider failure ends `failed` with cause and next step and keeps the session open.
- Actions and outcomes stay in the recorded conversation, in order, beside the answer they belong to.: pass — The conversation record keeps steps and outcomes; the e2e reads back the completed and failed records in order before the answer.
- A proposed change is presented in the session before application, naming the file, with added and removed content distinguishable.: pass — One `proposal` per file is raised with nature and added/removed lines before any write; the e2e reads creation and modification proposals.
- A proposed change is applied only after a recorded decision; accepting applies it, rejecting leaves the file as it was, and either outcome is stated.: pass — `apply_proposal` runs only on acceptance; rejection records without writing and both outcomes are reported in `decision` events.
- A decision is applied exactly once; recording the same decision again neither applies nor discards it a second time.: pass — An already-decided proposal reports its recorded outcome and changes no file; the e2e re-records a decision and finds the files unchanged.
- When one answer proposes several changes, each is presented and decided on its own and the session states each outcome.: pass — Proposals are per file and `decide` targets one proposal; the e2e accepts one and rejects another of the same answer.
- The conversation — messages, answers, actions and change decisions — is preserved and readable again after a restart.: pass — Dialog, steps and decisions are persisted; the e2e restarts the process and reads all earlier turns back in order.
- A new message after a restart continues the same conversation with earlier context and appends without altering earlier entries.: pass — The continuation prompt carries earlier messages and decisions and earlier turns are unchanged; the e2e checks both.
- When the work behind a session is unreachable, refuses, takes too long or returns an unreadable answer, the session stays open, states what happened and the next step, and earlier dialog stays intact.: pass — Failures become a `failed` outcome with cause and next step; the unreadable case was closed (audit area note) and the unit checks cover the modes. The e2e demonstrates the refused case end to end.
- After such a failure the next message is accepted and answered normally.: pass — The session survives failure; the e2e sends a following message that completes and delivers its answer.
- The whole set of behaviours is produced in one continuous interactive session over a project.: pass — `tests/e2e/run_session_e2e.py` drives one continuous session exercising the behaviours in order, with a single restart.
- The demonstration's evidence is recorded with the project and bounded, naming what was observed per behaviour.: pass — `docs/engine-behaviour-audit.md` section 6 records one named observation per behaviour, sufficient to decide from the recorded result.
- A regression makes the project's own verification fail.: pass — The session e2e is declared in `environment.yaml` and asserted by `tests/test_e2e.py` (run and green marker), so a broken behaviour turns the gate red; QA reports it green.
- Non-interactive parameterized operations keep their previous behaviour and are not dependent on a terminal.: pass — No non-interactive command contract changed; README states `forgel say` and the scripted commands keep their behaviour, and the existing surface checks remain.
- No tests were weakened or deleted without justification.: pass — The single replacement is justified and its named replacement `test_the_caller_decides_each_change_in_the_stream` is present in `tests/test_proposed_changes.py`, strengthening the scenario to cover two changes and one acceptance plus one rejection.
- Documentation is accurate and states behaviour, not volatile internal detail.: pass — README, `docs/engine-behaviour.md` and the audit were updated consistently; the audit's per-run numbers are labelled as recorded observations of a bounded run, which the task requires.

## Blocking

- none

## Test Removals

- none

- tests/test_proposed_changes.py::LiveCommandTest::test_the_caller_confirms_a_proposal_in_the_stream: replaced -> tests/test_proposed_changes.py::LiveCommandTest::test_the_caller_decides_each_change_in_the_stream (the scenario now raises two changes and drives one acceptance and one rejection over the live line contract)
