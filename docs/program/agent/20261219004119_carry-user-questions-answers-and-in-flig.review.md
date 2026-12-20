# Task Review: Carry user questions, answers and in-flight interruption over the daemon API

- Task: `20261219004119_carry-user-questions-answers-and-in-flig`
- Project: `forgel-1d2bf685`
- Verdict: **FAIL**
- Finished: 2026-12-20T06:23:51+00:00

## Summary

The change adds request identifiers and an `interrupt` operation to the daemon API, extends the `questions`/`answer` operations with explicit scope rules, question and settlement events on the live work-event stream, and the standalone contract documentation, and the declared test command passes. Review of the delivered contract text, however, shows one divergence from the task specification: the specification requires that an answer may be an offered option or options optionally together with the owner's own text, and its acceptance criteria list 'options together with own text' as a required accepted form, whereas the delivered contract states that a single-choice question takes an offered option or own text and 'never both'. That narrows a required answer form in the documented behavior, so the change is not accepted until the contract and the operation agree with the specification.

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

- FR-1: list every pending agent question in the caller's scope, oldest first, as one ordered list.: pass — The contract documents listing pending questions oldest first as one ordered list and describes the scope rules for the listing.
- FR-2: each listed question carries text, agent, project, ordered option labels and descriptions, single/multi-select indication and own-text availability.: pass — The documented question object carries all of these fields.
- FR-3: explicit project confines question listing, answering, declining and interruption to that project; no project returns every project's pending questions labelled with their project.: pass — The contract states the confinement rules for listing, answering and interruption, and the labelling in the unconfined mode.
- FR-4: listing is read-only and approval or staging gates are never presented as agent questions.: pass — The contract states listing never answers, declines, withdraws or advances a question and that a gate is never presented as an agent question.
- FR-5: only agents allowed to ask the owner may put a question; the allowance rules are unchanged.: pass — The change does not alter the allowance rules, consistent with the non-goal.
- FR-6: pending questions and settlements are announced on the live event stream for the subscriber's scope, shared with progress reports; listing announces nothing.: pass — The contract adds `question` and `question_settled` events, describes announcement on subscribe and on new questions, scoping, and that listing announces nothing.
- FR-7 / AC-4: an answer may be one option for a single-choice question, any number of options for a multi-select question, own text alone, or options together with own text; declining is a separate settled decision.: fail — The delivered contract (`docs/daemon-api.md`, `answer` operation) states that a single-select question takes exactly one offered option or the owner's own text and 'never both', narrowing the required accepted form 'options together with own text' named by FR-7 and AC-4.
- FR-8 / AC-5: empty answers, unknown options, several options for a single-choice question, and operations on unknown or already settled questions are rejected with structured errors and no state change.: pass — The contract names each rejected case, the structured error and that the question keeps its state.
- FR-9 / AC-6: a settled question leaves the pending list, cannot be settled again, reaches the asking agent exactly once, and a group delivers only after every question is settled.: pass — The contract states each of these settlement and delivery properties.
- FR-10 / AC-7: a daemon-API answer is the shared settled question, lets the waiting agent continue without the engine command surface, and simultaneous answers settle once.: pass — The contract states the shared settlement and that the waiting agent continues; the shared-state requirement is covered by AC-14.
- FR-11 / AC-9: an in-flight request can be interrupted through the daemon API at the next step boundary, leaving other requests and projects unaffected.: pass — The contract defines `interrupt`, its parameters and the step-boundary behavior, and the implementation is covered by the passing task test command.
- FR-12 / AC-10: an interrupted request ends with an interrupted outcome, keeps its partial answer, is recorded as interrupted, leaves the session usable and lets queued messages start in order.: pass — The contract describes the interrupted result, the kept delivered text, the interrupted recording, session dialogue continuity and ordered start of queued messages.
- FR-13 / AC-11: interruption leaves pending agent questions and pending file-change confirmations untouched; a later answer settles without resuming the interrupted request.: pass — Stated explicitly in the `interrupt` section of the contract.
- FR-14 / AC-12: interrupting an unknown, finished or not-running request reports nothing interrupted; a naturally completed request keeps its outcome; repeating has no further effect.: pass — The contract names the reasons `unknown`, `finished`, `not_interruptible` and `already_interrupted` and the no-effect semantics.
- FR-15 / AC-13: the operations are part of the versioned API and return structured results and errors; malformed requests or incompatible versions are refused before any change; daemon start, stop and status stay engine operations.: pass — The contract keeps the version field and the structured error codes, adds `interrupted`, and keeps the daemon life cycle outside the API.
- FR-16 / AC-14: the running daemon serves the operations and shares one question state and one set of running requests among concurrent clients.: pass — The contract states the shared question state and running requests across clients while the daemon keeps serving.
- FR-17 / AC-15: the standalone contract documents listing, answering, declining, interruption, project scoping, related events, results/errors and versioning well enough for a third-party client.: fail — The contract is complete in coverage, but the documented `answer` rules omit the required 'option together with own text' form for a single-choice question, so a client author implementing from the text alone would build a client that refuses a required answer form.
- FR-18 / AC-16: existing question and interruption behavior of the surfaces current clients use is unchanged and not weakened.: pass — The attributed change keeps the parameterized operations and updates only the documented scope behavior of listing to the two project modes; the declared test command passes.

## Blocking

- docs/daemon-api.md documents that a single-choice question takes an offered option or own text and 'never both', while the specification (FR-7, AC-4) requires that an answer may combine offered options with the owner's own text; the operation and its documented contract must accept that required form.

## Test Removals

- none


