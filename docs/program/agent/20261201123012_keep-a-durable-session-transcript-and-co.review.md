# Task Review: Keep a durable session transcript and continue the dialogue in the same context

- Task: `20261201123012_keep-a-durable-session-transcript-and-co`
- Project: `forgel-1d2bf685`
- Verdict: **PASS**
- Finished: 2026-12-01T18:48:13+00:00

## Summary

The attributed change implements a per-working-place durable conversation for the interactive client: a new transcript store writes one completed turn per line and reads back whole turns only, so an abrupt end loses nothing that was completed; the session loads the stored turns into the same composition used live, continues to write them as turns end, and hands the earlier turns of the conversation to the engine together with the new message. Interrupted, failed and done answers keep their state, owner messages are kept as the already-masked text the session showed, the store is keyed by the absolute working place so other places never mix in, and every other client behaviour (parameterised commands, install, startup engine check, no model access) is untouched. The README, CHANGELOG and tests were updated coherently, and the one removed test is replaced by a test that keeps the same masking assertions and adds the assertion that only masked text is kept.

## Requirements

- FR-1 Durable conversation: completed exchanges of an interactive session survive the client ending, the terminal closing and a machine restart.: pass — forgel_code/transcript.py appends each completed turn as one line and the session keeps after every finished turn; nothing is deleted when the client ends.
- FR-2 Automatic restore of the conversation in the same working place, without a separate action.: pass — InteractiveSession loads the stored turns into the composition at construction, so the dialogue is there as soon as the session starts.
- FR-3 Every owner message and agent reply restored exactly once, in order.: pass — One line per turn appended in composition order, and the written cursor prevents a turn from being written twice; load returns them in file order.
- FR-4 Robust keeping under an abrupt end: only completed exchanges are guaranteed and the rest must read back.: pass — Text after the last whole line is treated as an unfinished turn and skipped, so a partial write never corrupts the readable history; a still-arriving answer is not written until it ends.
- FR-5 Keeping does not disturb the dialogue.: pass — Keeping is guarded by a lock and a failure to write is swallowed by sync, which returns 0 and lets the dialogue continue.
- FR-6 Context continuity: earlier turns of the conversation reach the agent in order with the new message.: pass — speak and the say intent capture the earlier blocks before the new turn and prepend the new message to a request that lists the earlier turns in order.
- FR-7 Conversation scoping by working place.: pass — The store file name is the hash of the absolute working directory, so another place's turns are never read or sent.
- FR-8 Owner text kept and restored unaltered, including non-Latin text, line breaks and long messages.: pass — Owner turns are stored as their text in JSON with ensure_ascii disabled, and the new message is passed first and unchanged in the request.
- FR-9 Interrupted replies are kept, shown and marked distinguishably from completed and failed ones.: pass — INTERRUPTED is among the kept states and the labels are used for display, with the interrupted wording also appended to the turn the agent receives.
- FR-10 Interruption survives a restart in its place, earlier exchanges unaffected.: pass — The stored state is restored with the turn and earlier turns are read independently of it.
- FR-11 A message after an interrupted reply continues the same conversation, with the interrupted reply among what the agent receives.: pass — Interrupted agent blocks are turned into context lines that include their text and the interrupted marker.
- FR-12 Restored replies keep the marked-up appearance of the live session.: pass — The stored items are replayed into the same composition and rendering path used live, so no raw markup is reintroduced.
- FR-13 Speaker distinction in restored history.: pass — Restored turns keep their owner/agent role, which the composition already uses for the live distinction.
- FR-14 An incrementally produced reply is restored as its finished reply.: pass — A live answer is not written until it has ended, and its final items are stored as a whole.
- FR-15 Full-length restored scrollback with long conversations and large pasted messages.: pass — The restored turns go into the existing block list and scrolling, so all of them are reachable; the new conversation test covers long and multi-exchange restoration.
- FR-16 Preserved behaviour and thin client.: pass — The parameterised commands, install and startup engine check are untouched; the change only adds a local store and context passed as say text, and adds no model call or project-file read.
- AC-1/AC-2 restore after normal and abrupt end, observed in tests and by review.: pass — tests/test_conversation.py drives two sessions in the same place against the stub engine and asserts the stored order; the abrupt-end path is covered by whole-line reading.
- AC-3/AC-4 follow-up depends on an earlier turn, owner text faithful, and other working places never mix in.: pass — The request carries the earlier turns and the store is keyed on the absolute place; the test checks the request text reaching the stub.
- AC-5 interrupted reply kept, marked and continued after.: pass — The interrupted state is stored and its text participates in the next request.
- AC-6 marked-up reply restored with speaker distinction and complete.: pass — Restored items are replayed through the same renderer as the live reply and a live answer is stored only when finished.
- AC-7 scrollback and usability with many exchanges and large messages, judged by review.: pass — The restored history uses the existing scrollback; the conversation test exercises repeated exchanges and a large pasted message.
- AC-8 preserved scripted usage, stable installation, startup engine check, thin client.: pass — No change to cli/commands/engine startup; the store is the only client-side addition and nothing calls a model or reads project files.
- Sensitive content: the kept conversation is subject to the same masking expectations as the live session.: pass — Owner turns are stored as the already-masked text; the removed test was replaced by test_no_key_material_is_kept_in_the_conversation, which keeps the masking assertions and adds the kept-file assertion.
- Documentation states behaviour and stable interfaces, and is judged by reading.: pass — README and CHANGELOG describe restore, continuation, interruption, scoping and preserved behaviour without volatile implementation detail.

## Blocking

- none

## Test Removals

- line:def test_the_session_keeps_no_transcript(self) -> None:

- tests/test_interactive.py::SecretTest::test_the_session_keeps_no_transcript: replaced -> tests/test_interactive.py::SecretTest::test_no_key_material_is_kept_in_the_conversation — the conversation is now kept, so the same assertions guard the masking and additionally assert the kept file exists and holds only the masked text.
