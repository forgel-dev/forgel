# Task Review: Carry user questions, answers and request interruption over the daemon API

- Task: `20261220111927_carry-user-questions-answers-and-request`
- Project: `forgel-1d2bf685`
- Verdict: **PASS**
- Finished: 2026-12-21T13:30:18+00:00

## Summary

The attributed change is a small, coherent refinement of the daemon question-and-interruption surface: the request registry now remembers the operation of an ended request and reports it in interrupt outcomes (finished / not_interruptible), the standalone API document is corrected so it states the pending-question scope rules, the closed-answer versus declined-but-still-answerable rule, and the failure-message rule accurately, and the daemon-level integration tests gain three focused cases (daemon active project never driving question scope, declined-then-answered settlement semantics, and distinct interruption outcomes with a duplicate-id refusal). The documentation is prose judged by reading and matches the stated behaviour, no test was removed or weakened (only added), no unrelated, temporary or generated file is carried by the change, and the QA gate passed. No requirement in the specification is left unmet by the change.

## Reviewed Change

The task's own work only, from the files and commits attributed to it; work
other tasks recorded before it or between its commits is not part of it.

- `docs/daemon-api.md`
- `src/forgel/api_requests.py`
- `tests/test_daemon_questions_interrupt.py`
- `src/forgel/api_questions.py`
- `src/forgel/daemon_api.py`
- `src/forgel/forwarding.py`

## Requirements

- R1 — Pending questions are readable with prompt, asking agent, ordered options with description, multi-select flag, free-text availability and project.: pass — Question listing over the daemon surface is present in the reviewed state and the attributed test work exercises the full question payload; no defect found.
- R2 — With a project set (request or session), only that project's questions, oldest first, labelled; the daemon's own active project is never substituted.: pass — The added test test_the_active_project_never_decides_the_question_scope sets up a running task in another project so the daemon's active project is non-empty and verifies the scoped reading still returns only the requested project's questions; the documentation states the same rule.
- R3 — With no project set, questions of all projects as one ordered list, each naming its project.: pass — The same added test verifies the no-project reading returns both projects' questions in order with their project labels and a null project scope.
- R4 — An unresolvable project scope is a failure, never an empty list; an empty scope succeeds and says so in plain words.: pass — The document now states explicitly that an unresolvable scope is a failed reading and that an empty scope still succeeds with plain text stating no decision is waiting; behaviour is covered by the existing structured-error test.
- R5 — Answers by one option, several options (multi-select), free text, or options plus free text.: pass — No regression in the attributed diff; the answer paths are exercised by the existing and added tests.
- R6 — Non-fitting answers are refused with a clear reason and the question stays pending.: pass — Documentation of the refused cases was tightened and remains accurate; refusal behaviour unchanged and covered by tests.
- R7 — Answers attach to their own question and asking agent; group hand-over only once all are settled; hand-over happens once.: pass — The added settled-answer test asserts delivery occurs once and the delivered queue is empty afterwards; the document states the group and once-only rule.
- R8 — Decline records no decision, leaves the pending list, and a later answer is still accepted (including a planning question resuming the plan).: pass — The added test declines, re-declines (refused), then answers the same question successfully and observes the single delivery; the document now states this rule explicitly.
- R9 — An answered question is closed: further answer or decline is refused, recorded answer unchanged; a settled question cannot be declined again.: pass — The added test covers decline-twice refusal and decline-after-answer refusal with the stored answer verified unchanged.
- R10 — Answering or declining an unknown or out-of-scope question fails with a clear reason and changes nothing.: pass — Documentation keeps the unknown-question and out-of-project refusal statement; behaviour unchanged.
- R11 — A client-started request can be stopped by its identifier and ends at its next step boundary with the interrupted outcome carrying delivered text.: pass — Interruption by client identifier is served through the registry stop flag; the interrupted outcome carries the delivered answer text, as the document states.
- R12 — Every stop reports whether it stopped the request and, when not, why, distinguishing unknown, finished, not stoppable and already being stopped.: pass — api_requests.Registry.interrupt now also reports the operation for finished and non-interruptible requests; the added test asserts all four distinct reasons and that only the accepted stop sets the stop flag.
- R13 — A stop naming no identifier is refused; the same identifier cannot be in flight twice and is reusable after the earlier request ended.: pass — Registry.begin raises RequestConflict for an in-flight duplicate and clears the identifier from the finished map on reuse; the added test exercises the conflict, and identifier-less stops are rejected by parameter validation.
- R14 — With a project set, a running request of another project is out of reach and reads as unknown.: pass — Registry.interrupt compares the running handle's project and returns the unknown reason when it differs; the added test asserts the unknown outcome carries no project field.
- R15 — Every outcome states success or failure with a stable reason and readable message; failure is never reported as success.: pass — The document's envelope text field now explicitly permits a human-readable failure message while keeping success/failure determined solely by ok and the stable error reason; consistent with the code.
- R16 — Version mismatch names the client version and supported versions; a supported version is always served.: pass — The document states the version rule and the structured version_mismatch error with client_version and supported_versions; unchanged by this diff and still accurate.
- R17 — A refused request leaves the daemon running and serving the next request normally.: pass — Each added test performs a refusal and then a subsequent accepted exchange against the same running daemon, demonstrating continued service.
- R18 — The standalone daemon API document describes reading, answering (one option, several, free text), declining and stopping, with outcomes and reasons, the decline-records-no-decision rule and the answered-is-closed rule.: pass — Reviewed as text: the sections on listings, answer and interruption state the scope rules (request project, session project, no active-project substitution, failure for an unresolvable scope), the closed-answer versus declined-and-still-answerable distinction, the error code and message behaviour, and the interruption outcome reasons. A client author can implement these from the document alone.

## Blocking

- none

## Test Removals

- none


