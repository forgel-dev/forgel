# Task Review: A continuing Forgel Code session keeps its dialogue with the next message

- Task: `20261213195445_a-continuing-forgel-code-session-keeps-i`
- Project: `forgel-1d2bf685`
- Verdict: **PASS**
- Finished: 2026-12-13T21:21:56+00:00

## Summary

The change gives the code-repository client one coherent addition: the earlier turns of the session are no longer dropped from the request. `composed()` renders every earlier block through `context_lines` (words, actions with their outcomes, proposals with the recorded decision), puts the owner's message first and unaltered, then carries the turns nearest the message within a bounded request, reporting how many turns were left out both to the owner and inside the request; the previous `request_text` that deliberately sent the message alone is gone, and both send paths (plain message and slash `say`) use the new composition. The action line now settles its outcome through the composition so a recorded result is what later turns carry. Documentation (README, CHANGELOG) is updated to the delivered behaviour and states no volatile implementation detail; tests were extended (stub engine emitting actions and proposals, NOTICE import, delivery proof in `tests/test_release_audit_session.py`), none removed or weakened, and the attributed files are all in scope. QA's environment gate, which includes the real-terminal installed-client runs against the real engine, is green, and the client-side restart/continuation behaviour is additionally exercised on a pseudo-terminal by the delivery proof. Nothing in the diff contradicts a product decision or adds unrequested behaviour, and the bounded-carriage arithmetic keeps the message whole, so the implementation matches the specification.

## Requirements

- FR-1: every next message of a continuing session is answered inside the same conversation, earlier messages and answers in the order they happened, earlier turns staying in view: pass — `composed()` builds the request from the composition's completed blocks in order and both send paths use it; the transcript keeps the earlier turns on screen.
- FR-2: actions performed while answering an earlier message, with their results, stay part of the conversation: pass — `context_lines` renders action entries and the action line now takes its outcome from `composition.action_outcome(data)`, so the recorded result travels with the turn.
- FR-3: decisions taken on proposed changes stay part of the conversation: pass — Proposal blocks are rendered with their decision and are carried as earlier turns; the stub engine and delivery proof were extended to drive a proposal and its answer.
- FR-4: the conversation survives a stop and restart in the same working place and is answered from afterwards: pass — Kept per working place by the transcript and reloaded into the composition; the new test covers restart and the next message being composed from the restored turns.
- FR-5: an interrupted answer keeps its delivered part, is shown as interrupted, and the next message continues from it: pass — The interrupted state is preserved in the transcript and the delivered items are rendered by `context_lines`, so the following request carries them; the existing interruption display is unchanged.
- FR-6: the owner's text reaches the work unaltered, a line break never sends, a very long message is delivered whole, and left-out turns are counted to the owner: pass — The message is placed first and never truncated or rewritten; context is appended only after it, the carried turns are chosen nearest the message, and `note_left_out` states the count when turns do not fit.
- FR-7 / AC-9: a real interactive terminal session against the real engine shows the exchange, the next message answered from it, and a multi-line message arriving whole: pass — The real-terminal installed-client gate in the environment contract is green (QA), and the client-side restart/continuation and multi-line behaviour is additionally exercised through the installed client on a pseudo-terminal in the delivery proof.
- Documentation describes the delivered behaviour and stable interfaces, judged by reading, with no test reading documentation: pass — README and CHANGELOG describe the carried turns, the never-shortened message and the left-out count; no volatile internal detail and no documentation-reading test was added.
- The change is one coherent set: no unrelated, temporary, debug or generated file, and no weakened or deleted test: pass — Only interactive.py, README, CHANGELOG and the two relevant tests are attributed; test edits extend the stub and proofs, no test was removed and no unrelated file was committed.

## Blocking

- none

## Test Removals

- none


