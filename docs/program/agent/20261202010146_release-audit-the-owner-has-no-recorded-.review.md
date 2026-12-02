# Task Review: Release audit: The owner has no recorded observation that the installed terminal client streams

- Task: `20261202010146_release-audit-the-owner-has-no-recorded-`
- Project: `forgel-1d2bf685`
- Verdict: **PASS**
- Finished: 2026-12-02T05:11:55+00:00

## Summary

The attributed change closes the audit finding on the engine side of the interactive environment: the continuous session gate now carries the same scenario twice — once over ordinary pipes with no terminal present and once with the session's input and output attached to a real terminal device (a pseudo-terminal in raw mode, no window or emulator) — and every named observation is recorded for both transports in the behaviour audit and the behaviour specification, with the outcome sequence and the transport-aware failure message updated accordingly. The single-message check was replaced by a two-message check that asserts the same behaviour plus a second concurrent message and submission-order handling in both transports, which is an allowed 'replaced' justification with the replacement present in the change. The diff is limited to the session gate, its README section, the environment declaration comment and the two behaviour documents; no unrelated, temporary or generated product file is committed, no test that reads a documentation file was added, and the existing non-interactive surface is untouched (QA: pass, local and environment gate; three environment e2e runs pass). The requirements describe engine-side behaviour that the repository already delivers; the client screen remains its own proof, as the specification's risks and assumptions state.

## Requirements

- FR-1: Submitting a free-text request produces answer content readable before completion, and a consumer can tell unfinished from final content.: pass — The session gate reads the answer in live pieces before the request outcome and asserts the pieces join to the finished answer; the audit records this as S2 confirmed in both transports.
- FR-2: A running answer can be interrupted; production stops, the partial answer stays available marked as interrupted, and a further request is accepted.: pass — The scenario interrupts an answer in progress, keeps the delivered part marked interrupted in the recorded dialog, and the next request completes in the same session (S5; interrupt outcome recorded as interrupted in the outcome list).
- FR-3: A message sent while an answer is produced is accepted without loss and handled after that answer, in submission order.: pass — The replacement check sends two messages during the answer, asserts both own requests are accepted immediately, that their first work follows the first answer's outcome in submission order, and that both are answered in full and unchanged — carried in both transports (S3).
- FR-4: Each action becomes observable while the answer is in progress, in occurrence order, with target, result and running/succeeded/failed state.: pass — The scenario asserts a successful and a failing file read, each reported as running and then finished with its target and outcome, in order and before the answer; the failed action does not end the session (S6).
- FR-5: A file change is shown as a diff with distinguishable added and removed content and is not applied before an explicit decision; the decision is visible and the outcome matches it.: pass — Proposals for a created and a modified file are asserted as awaiting a decision with the files unchanged, then decided individually; rejection leaves files untouched, acceptance writes exactly the shown lines, and outcomes are visible in the session (S7–S10).
- FR-6: The conversation and context survive a restart of the driving program and a new message continues the same conversation.: pass — The gate restarts the session with an undecided change outstanding, asserts the earlier dialog and the proposal come back, and that a continuation request sees the earlier messages in its context (S9–S10).
- FR-7: On an engine failure the session stays usable and the failure states what happened and the next action.: pass — A refused request ends failed with cause and next step, earlier turns stay intact, and a later message in the same session is answered normally (S11); the audit states this difference in failure handling was closed.
- FR-8: Automated, non-interactive use keeps its previous outcomes and completes a single request without interactive display or decision.: pass — No non-interactive surface was changed by this diff; the attributed changes touch only the session gate, its documentation and an environment comment, and the declared test and e2e gates pass.
- FR-9: A request whose answer never becomes readable before completion is reported as a failed request, never as one completed block.: pass — The audit records the closed difference: an unreadable answer now ends the request with cause and next step instead of continuing without an outcome, observed as S11.
- FR-10: The engine's existing non-interactive behaviour, including how a consumer learns which engine it talks to, remains available and unchanged.: pass — The diff contains no engine code change; only the session gate, its README, the environment comment and the two behaviour documents changed.
- AC-1 to AC-10 (observable outcomes) are exercised by the declared session gate in both transports and recorded as named observations.: pass — The gate now runs the same scenario over pipes and over a real terminal device, naming the behaviour and the transport on failure, and records one observation per behaviour for both transports; QA and the three environment e2e runs pass.
- The change is a whole, internally consistent unit and records evidence for the audit finding without adding unrelated, temporary or generated files.: pass — Attributed files are the session gate, its README section, an environment comment and the two behaviour documents; the audit, the specification and the gate agree on the request sequence, outcomes and transport coverage. Untracked program reports in the worktree are runtime bookkeeping, not product files, and no documentation-reading test was added.
- Test removal policy: the removed single-message check is justified as replaced, and the named replacement exists in the change.: pass — The replacement check for two messages sent during an answer is present and asserts the original behaviour plus the second concurrent message and its ordering, in both transports.

## Blocking

- none

## Test Removals

- none

- tests/e2e/run_session_e2e.py: 'a message sent during an answer is answered after it': replaced -> 'two messages sent during an answer survive and run after it in the order they were sent', which asserts the same one-message behaviour plus a second concurrent message and its ordering, in both transports
