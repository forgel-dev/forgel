# Task Review: Carry user questions, answers and request interruption over the daemon API

- Task: `20261220111927_carry-user-questions-answers-and-request`
- Project: `forgel-1d2bf685`
- Verdict: **PASS**
- Finished: 2026-12-20T12:50:45+00:00

## Summary

The task's attributed work closes the remaining gaps in the daemon's questions/answers/interrupt surface: the standalone contract document now states precisely that a question that already carries an answer is closed to any further answer or decline while a decline records no decision and leaves the question answerable later, that an unresolvable project in the reading scope is a failed reading rather than an empty list while an empty scope succeeds and says so in plain words, and that a failed outcome may carry a human-readable message alongside the stable reason; every pending question in the listing now always carries its project label, including under an explicit project scope; and the request registry remembers the operation of ended and non-interruptible requests so a refusal to stop names what it refused to stop. The accompanying tests drive a real daemon over its socket endpoint and cover the active-project-never-scopes rule, empty-scope success, unknown and cross-project declines leaving the question untouched, decline-then-answer-then-closed semantics with hand-over-once, and the four distinct stop outcomes (not interruptible, already interrupted, finished, unknown) including the duplicate-identifier conflict. The change is coherent, limited to the requirements, contains no committed temporary or generated files and no test that reads documentation; the standalone document is accurate as read, describing reading, answering by options and free text, declining, and stopping a request together with the outcomes, reasons and decline/closed rules a client author needs.

## Reviewed Change

The task's own work only, from the files and commits attributed to it; work
other tasks recorded before it or between its commits is not part of it.

- `docs/daemon-api.md`
- `src/forgel/api_requests.py`
- `tests/test_daemon_questions_interrupt.py`
- `src/forgel/api_questions.py`

## Requirements

- R1 — Pending questions are readable with prompt, asking agent, ordered options with label and description, multi-select flag, always-available free text and the owning project.: pass — question_store.Question.payload() carries prompt, agent, ordered options, multi_select and free_text, and the listing attaches the project reference.
- R2 — A project set on the request or for the session scopes the reading to that project, oldest first, labelled; the daemon's active project is never substituted.: pass — scope_project resolves the explicit project or the session project only; list_questions now labels every entry with its project id; test_the_active_project_never_decides_the_question_scope proves the daemon's active project is ignored.
- R3 — With no project set, every project's pending questions appear as one ordered list naming each project.: pass — pending_questions iterates all ledger projects when the scope is empty and labels each item; ordering is by asked_at then id.
- R4 — An unresolvable project in scope is a failure, never an empty list; an empty scope succeeds and says there are none.: pass — scope_project returns the ProjectError text and list_questions returns ok=false with that reason; the empty case returns the 'no pending decision' text, asserted by test_reading_an_empty_scope_succeeds_and_says_there_are_none.
- R5 — Answers accepted as one option, several options on multi-select, free text, or options with free text.: pass — Covered by the existing answer path and the daemon-API tests that exercise each form.
- R6 — Malformed answers (unknown option, several options for single-select, empty multi-select) refused with a clear reason and the question left pending.: pass — Refusals return structured operation_failed with a message and leave the question unchanged; the document states the same rule.
- R7 — Answers are attached to their question and asking agent, delivered only when the whole waiting set is settled, and never handed over twice.: pass — Delivery-once is asserted in the added settled-semantics test (deliveries drained after hand-over) and in the existing simultaneous-answer test.
- R8 — A decline records no decision, removes the question from the pending list, and the question stays answerable later, resuming a plan.: pass — The added test declines, sees an empty listing, answers afterwards and observes status answered; the document states the rule explicitly.
- R9 — An answered question is closed to further answers and declines and keeps its recorded answer; a settled question cannot be declined again.: pass — The added test confirms a second decline and a decline after an answer are refused and the recorded answer is unchanged; the document now states this exactly.
- R10 — Answering or declining an unknown question, or one of another project, fails with a reason and changes nothing.: pass — The added looping check covers both an unknown id and another project's id for decline, and asserts the target question stays pending with no answer.
- R11 — A request started with an identifier can be stopped and ends at its next step boundary with the interrupted outcome carrying the delivered text.: pass — Registry marks the handle's stop flag; the existing interruption tests assert the interrupted outcome with the partial answer text.
- R12 — Every stop reports whether it stopped the request and why not, distinguishing unknown, finished, not interruptible and already being stopped.: pass — test_interruption_outcomes_are_distinct_and_only_accepted_stops exercises all four reasons and the accepted stop; the registry now also names the operation of an ended or non-interruptible request, matching the already-uniform outcome shape.
- R13 — A stop naming no identifier is refused before anything is stopped; an identifier in flight cannot be reused until the request ended.: pass — The added test asserts the RequestConflict on duplicate begin and the registry-clearing on finish; empty-id refusal is handled in interrupt_request before any registry action.
- R14 — With a project set, another project's running request is out of reach and reads as unknown.: pass — Registry.interrupt returns 'unknown' when the running handle belongs to another project, and the unknown outcome carries no project.
- R15 — Every outcome states success or failure structurally with a stable reason and readable message; no failure as partial success.: pass — Success and failure travel as ok/kind/text/error envelopes and result-frame error codes; the document now notes that a failed operation may still carry human text without changing the structural rule.
- R16 — Version mismatch names the client version and the supported versions; a supported version is always served.: pass — Pre-existing contract behaviour, described in the compatibility section and asserted by the version-mismatch check.
- R17 — A refused read, answer, decline or stop leaves the daemon running and serving the next request.: pass — The added tests interleave refused exchanges with accepted ones against the same running daemon.
- R18 / A16 — The standalone daemon API document describes reading, answering by one option, several options and free text, declining and stopping, with outcomes and reasons, the no-decision decline rule and the closed answered question, verified by review.: pass — Read as text: the questions section states project scoping, the failed unresolvable scope versus a successful empty scope, the read-only nature of listing; the answer section states the validation refusals, the closed answered question and that a decline records no decision and stays answerable; the outcome table and the interrupt section describe the results and the refusal reasons. No technical or volatile implementation detail is added and no test reads the document.
- A1–A15 — Acceptance criteria for scoped listing, all-project listing, failure and empty-scope outcomes, answer forms, refusals, decline and closure semantics, out-of-scope failures, stopping outcomes and reasons, duplicate identifiers, project-confined stopping, uniform outcomes, version reporting and continued service after refusal.: pass — Each accepted behaviour is exercised by the daemon-API test module over a real daemon socket; QA reports the task test command passing, and the added tests close the specific gaps (active project never scopes, empty scope wording, unknown/cross-project decline, decline-answer-close sequence, four distinct stop outcomes, in-flight identifier conflict).

## Blocking

- none

## Test Removals

- none


