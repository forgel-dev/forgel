# Task Review: Carry user questions, answers and in-flight interruption over the daemon API

- Task: `20261219004119_carry-user-questions-answers-and-in-flig`
- Project: `forgel-1d2bf685`
- Verdict: **FAIL**
- Finished: 2026-12-20T10:15:31+00:00

## Summary

The question listing, answer delivery, refusal rules and in-flight interruption are present and the deterministic gates (QA, task test command) pass, so the core functional requirements read as satisfied. However, the attributed final change still ships the unrequested live work-event-stream question delivery: docs/daemon-api.md adds the `question` and `question_settled` event kinds plus the paragraph about question events following the subscription scope, and the implementation files (src/forgel/event_stream.py, src/forgel/daemon_api.py) remain in the attributed set; the requirements only ask for the pending-question listing, answer delivery/refusals, interruption and their documentation, and the rules forbid adding interfaces the requirements do not name. The controlling agent's claim that f7ecffc removed exactly those rows is not borne out by the attributed final diff, which still contains them. Relatedly, the single test covering that delivery (tests/test_daemon_questions_interrupt.py, QuestionStreamTest.test_the_event_stream_announces_questions_and_settlements, with helpers _StreamClient and _find_event) was deleted with the justification that the scenario is gone and was out of scope, yet the documented and implemented stream delivery is still in the change — so either the documentation now describes behaviour the daemon no longer emits (a divergence a client author would be misled by) or the deleted test was the only coverage of a shipped behaviour; both are blocking. There is also a leftover inconsistency in docs/engine-behaviour.md, where the new text saying `forgel questions` with no project lists every project's open questions sits under the unchanged statement that a session with no project reports no questions even while questions wait in projects.

## Reviewed Change

The task's own work only, from the files and commits attributed to it; work
other tasks recorded before it or between its commits is not part of it.

- `docs/daemon-api.md`
- `docs/engine-behaviour.md`
- `src/forgel/agent.py`
- `src/forgel/api_questions.py`
- `src/forgel/api_requests.py`
- `src/forgel/client_cli.py`
- `src/forgel/daemon_api.py`
- `src/forgel/event_stream.py`
- `src/forgel/forwarding.py`
- `src/forgel/live.py`
- `src/forgel/preemption.py`
- `src/forgel/questions.py`
- `tests/test_daemon_api.py`
- `tests/test_daemon_questions_interrupt.py`
- `docs/program/agent/20261219004119_carry-user-questions-answers-and-in-flig.md`
- `docs/program/tasks/20261219004119_carry-user-questions-answers-and-in-flig.json`

## Requirements

- FR-1: a client can list pending agent questions with prompt, options, single/multi-select kind and asked time, oldest first: pass — The `questions` operation result fields are documented in docs/daemon-api.md and the attributed code (src/forgel/api_questions.py, src/forgel/daemon_api.py) implements the listing; QA and the task test command pass.
- FR-2: listing follows caller scope (project parameter or session), never the daemon's active project, and each entry names its project: pass — Documented and implemented; the entry object carries `project` and the daemon active project is not substituted.
- FR-3: no approval/staging gate reported as a question; listing is read-only; empty listing is a successful outcome: pass — Documented explicitly and covered by the passing tests.
- FR-4: answer delivered to a named pending question lets the waiting agent resume and removes it from the pending list: pass — Implemented through the `answer` operation; tests pass.
- FR-5: accepted answer forms match established behaviour (single-select exactly one option or own text alone, never both; multi-select several options with optional own text; decline is a settled decision): pass — The documented and implemented forms match the requirement.
- FR-6: empty, unknown-option, several-for-single-select and option-plus-text answers are refused with a stated reason and leave the question pending: pass — Refusals are documented with error `operation_failed` and a stating message; covered by passing tests.
- FR-7: answers to unknown or no-longer-pending questions are refused with a stated reason and record nothing: pass — Documented and implemented.
- FR-8: a named in-flight request stops, ends as interrupted keeping the answer text already delivered, and the daemon serves the next request normally: pass — Implemented via preemption/RequestInterrupted and the `interrupt` operation; documented in docs/daemon-api.md.
- FR-9: interruption outcome reports whether anything stopped and distinguishes unknown, finished, not_interruptible and already_interrupted: pass — The `reason` enumeration is documented and implemented.
- FR-10: interruption respects project scope, treats another project's request as unknown, and repeated interruption changes nothing: pass — Documented and implemented.
- FR-11: the standalone daemon API documentation correctly describes the pending-question listing, the accepted and refused answer forms including declining, the interruption operation with its reasons and interrupted outcome, and the protocol version: fail — docs/daemon-api.md additionally documents `question` and `question_settled` events on the live work-event stream and a paragraph on question events following the subscription scope. That delivery is not part of the task's requirements, its only test was deleted with the justification that the scenario is gone, and the document is therefore not shown to match the shipped daemon (it either describes events the code no longer emits or ships an unrequested interface).
- FR-12: the engine's established client-visible question behaviour is unchanged: pass — Existing question behaviour and its tests remain; QA and the task test command pass. Note the residual doc inconsistency in docs/engine-behaviour.md about a no-project session reporting no questions versus the new wording that lists every project's open questions.
- Requirement: the change must contain only what the specification asks for; no interfaces the requirements do not name: fail — The live work-event stream gains `question` and `question_settled` event kinds, carried by docs/daemon-api.md and implemented in src/forgel/event_stream.py / src/forgel/daemon_api.py. The requirements name only the pending-question listing, answer delivery/refusals and the interrupt operation; nothing asks for question delivery over the event stream, and the developer's own removal justification records that a prior review rejected it as out of scope. The attributed final diff still contains both the documentation rows and the delivery.
- Requirement: no test may be deleted without an allowed justification; a deleted test must be justified as removed, replaced or wrong: fail — tests/test_daemon_questions_interrupt.py: QuestionStreamTest.test_the_event_stream_announces_questions_and_settlements and its helpers _StreamClient and _find_event were deleted with the justification that the scenario is gone and out of scope, but the documented and implemented question stream delivery is still present in the attributed change, so the behaviour kept its code and docs while losing its only test.

## Blocking

- docs/daemon-api.md (with src/forgel/event_stream.py and src/forgel/daemon_api.py): the change adds the unrequested `question` and `question_settled` live work-event stream events and the subscription-scope paragraph for them — an interface the requirements never name. The attributed final diff still contains these rows, contrary to the claim that f7ecffc removed them.
- tests/test_daemon_questions_interrupt.py: removal of QuestionStreamTest.test_the_event_stream_announces_questions_and_settlements (and helpers _StreamClient, _find_event) is not covered by an allowed justification — the justification says the scenario is gone, while the stream question delivery is still documented and implemented in the same change, leaving a shipped behaviour untested.

## Test Removals

- none

- tests.test_daemon_questions_interrupt.QuestionStreamTest.test_the_event_stream_announces_questions_and_settlements: removed -> none; the test covered the unrequested question delivery over the live work-event stream that the review rejected as out of scope, and the accompanying helpers _StreamClient and _find_event were removed with it
