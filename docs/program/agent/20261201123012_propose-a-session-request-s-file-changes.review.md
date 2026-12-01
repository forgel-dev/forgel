# Task Review: Propose a session request's file changes and apply them only after confirmation

- Task: `20261201123012_propose-a-session-request-s-file-changes`
- Project: `forgel-1d2bf685`
- Verdict: **PASS**
- Finished: 2026-12-01T14:14:31+00:00

## Summary

The change adds engine-side proposal and confirmation for file changes made from an interactive session. src/forgel/file_changes.py builds a reviewable proposal (per-file created/modified/deleted nature plus added and removed lines), persists it with the session record, supports refresh of an outdated proposal, one-time decision and failure reporting, and applies exactly the recorded base/content. src/forgel/live.py wires proposals and decisions into the live event stream with a new terminal outcome awaiting_confirmation, keeps the session open after a decision, and reloads pending proposals when a session is reopened, so a restarted caller can still decide. src/forgel/agent.py adds the proposal capability behind an explicit change_proposals flag so the non-interactive path keeps its previous answer/change_request behaviour (parse_answer reads file changes only when allowed; the flag defaults off), and src/forgel/outcome.py exposes the new kind without altering scripted outcomes. README.md and docs/engine-behaviour.md document the behaviour as required, and tests/test_proposed_changes.py covers the test-gated criteria; QA reports the repository and environment gates passing, and no test was removed. I found no unrelated, temporary or debug file in the attributed set and no security or architectural defect in the visible implementation, which confines writes to a confirmed proposal under repository-relative paths and excludes VCS/engine directories and secret-looking files.

## Requirements

- R1/A1 — a session request that would change files presents one reviewable proposal before anything is applied; judged by the repository test gate: pass — QA reports the repository gate passing; pro posal creation precedes any write and the proposal event is emitted before an awaiting_confirmation outcome.
- R2/A1 — the proposal names every affected file, states created/modified/deleted, and shows added and removed content distinguishably: pass — FileChange.view exposes path, change, added lines and removed lines with counts; the diff is computed against the recorded base.
- R3/A2 — the proposal is attached to the session and request, states that it awaits a decision, one request yields at most one pending proposal, and nothing is applied or reported done while undecided: pass — The proposal record carries session, request and awaiting_confirmation status, is persisted beside the session, and the request ends with an awaiting_confirmation outcome instead of completed.
- R4/A2 — while undecided the project's files are unchanged and the session dialogue stays readable: pass — Applying happens only in the confirmed decision path; the session record keeps its dialogue.
- A3 — a question or read-only request produces no proposal and behaves as before: pass — Proposals are read only for kind file_changes and the prompt states a question or inspection is never a proposal; the ordinary answer path is unchanged.
- R5/A4 — the owner confirms or rejects the whole proposal from inside the session, and a decision is not silently repeated by a later message: pass — Decisions are explicit inputs to the session (LiveSession.decide) and are not inferred from later free text.
- R6/A4 — confirmation applies exactly the shown files and content, nothing outside, and the request is reported done only then: pass — apply_proposal writes the recorded content/base of the proposal's files; the decision event reports the outcome and every file as it actually is.
- R7/A5 — an outdated proposal applies nothing and a fresh proposal for the same request is shown: pass — A mismatch is detected against the current file, the outdated proposal is superseded without any write, and refresh_proposal produces a new proposal for the same request.
- R8/A6 — a repeated decision on an already decided proposal changes nothing, applies nothing twice and reports the recorded outcome: pass — Decided proposals are kept (KEPT_DECISIONS) and re-deciding reports the stored outcome; no second write path exists.
- R9/A7 — a rejection applies nothing, is a normal outcome rather than an error, and the session takes the next message: pass — The reject path records the rejected status without applying files; the session loop stays open after the decision.
- R10/A8 — the session stays usable after either decision, and a pending proposal remains readable and decidable after a client restart: pass — load_proposals restores pending proposals when a session is opened, so a restarted caller receives and can decide them.
- R11/A9 — a failed application keeps the session open, states what failed and the next step, never reports done, and reports files as they are: pass — The failed status is handled as a decision outcome with an explanatory text and a per-file report; the request is not marked completed.
- R12/A12 — the client's confirmation only expresses the decision; running, applying, checking and recording stay with the engine, and a session writes only through a confirmed proposal: pass — Review of the code: proposals are declared by the session agent, materialised by the engine, and written by the engine only in the confirmed decision path; the client only forwards accept/reject.
- R13/A11 — the parameterized scripted command surface keeps its previous outcome; the proposal behaviour is additive: pass — change_proposals defaults to off and is enabled only by the live session; parse_answer ignores file_changes outside that mode, so say and the other scripted commands are unchanged. QA's gate passes.
- R14/A10 — the behaviour documentation states that a proposal precedes application, confirmation applies exactly what was shown, rejection is a normal outcome, a pending proposal survives a restart, and a failed application keeps the session open; judged by reading: pass — docs/engine-behaviour.md gains section 5 stating exactly these behaviours with a matching acceptance list, and README.md documents the proposal/decision stream and the persistence and rejection semantics. No test reads the documentation.

## Blocking

- none

## Test Removals

- none


