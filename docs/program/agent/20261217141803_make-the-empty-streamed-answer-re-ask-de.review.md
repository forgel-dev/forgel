# Task Review: Make the empty-streamed-answer re-ask deterministic and the unit suite green

- Task: `20261217141803_make-the-empty-streamed-answer-re-ask-de`
- Project: `forgel-1d2bf685`
- Verdict: **PASS**
- Finished: 2026-12-17T14:56:26+00:00

## Summary

The attributed change is small and in scope: it makes the file-bridge model client wait for a partly written response file to settle before parsing it, so a still-being-written answer is no longer misread as unusable and asked for again, and it adds regression tests that pin down the exactly-once re-ask (empty streamed answer), the continued work after that re-ask, the single recorded accepted answer, and the no-re-ask behaviour for answers that carry content (plain reply and structured action). No existing test is removed, skipped or weakened, no attempt/retry counter is introduced, and no unrelated file, debug artifact or documentation change is included. The deterministic behaviour is exercised through the real live-session and bridge-client unit paths, and QA plus the repo test gate report green, matching the task's unit-level acceptance.

## Reviewed Change

The task's own work only, from the files and commits attributed to it; work
other tasks recorded before it or between its commits is not part of it.

- `src/forgel/model.py`
- `tests/test_live.py`
- `tests/test_model.py`

## Requirements

- A model service that returns an answer with no content causes the engine to ask again exactly once, and no further request beyond that one is made for that answer.: pass — tests/test_live.py::test_an_empty_streamed_answer_is_asked_again_exactly_once scripts an empty reply followed by a content reply against a live session and asserts exactly two service requests; StubModelService raises on any unexpected extra request, proving no further request is made. The bridge change in src/forgel/model.py additionally stops a partially written response file from provoking a spurious extra re-ask before the empty-content path is reached.
- After the single further request is answered, the work reaches its next step; the run is neither ended nor left waiting.: pass — The live test drives the session until the outcome event and asserts outcome 'completed' plus the recovered text, so the work reaches its next step and does not stall or end. Both bridge paths (complete and stream) now use the same settling helper, so an incomplete answer file no longer raises _UnusableAnswer and leaves the work waiting.
- An answer carrying content is not asked again, and the work proceeds with it as before.: pass — test_a_streamed_answer_with_content_is_not_asked_again and test_a_streamed_structured_action_is_not_asked_again assert a single service request and the expected completed outcome. The production change returns parsed JSON as soon as it is valid, so content answers are parsed on the first read and are unaffected.
- The run's own record shows one further request for an empty answer, neither duplicated nor missing.: pass — The live test asserts the recorded assistant turns contain only the accepted answer, recorded once, after two service requests; the service stub fails on any duplicate request. tests/test_model.py's partial-write tests show the bridge no longer duplicates or drops the one further request when the driver writes the response file in pieces.
- The engine's own test evidence reports no failing case.: pass — QA verdict is pass and the task test command exits 0; the attributed diff adds coverage without introducing failures or flaky paths (the partial-write tests use bounded 5s timeouts with deterministic driver threads).
- No attempt limit, retry counter or repeated-action counter that interrupts the development loop is present in the delivered behaviour.: pass — The diff introduces no counter or cap. The pre-existing BRIDGE_ATTEMPTS constant is untouched and outside this change; the new settling window in _response_json only waits for the driver's file to stop changing before the existing re-ask logic applies, and the re-ask remains per answer.
- No existing check of the affected behaviour is removed, skipped or weakened.: pass — The attributed diff contains only additions (the _response_json helper, StubModelService/_ServiceClient test helpers, and five new tests); no existing test, assertion or skip is altered, and the test-removal report lists none.

## Blocking

- none

## Test Removals

- none


