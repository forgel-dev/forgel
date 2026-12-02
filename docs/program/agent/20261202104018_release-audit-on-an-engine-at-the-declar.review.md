# Task Review: Release audit: On an engine at the declared minimum the session starts with no compatibility no

- Task: `20261202104018_release-audit-on-an-engine-at-the-declar`
- Project: `forgel-1d2bf685`
- Verdict: **PASS**
- Finished: 2026-12-02T14:25:50+00:00

## Summary

The attributed change is a focused release-audit fix. In `forgel_code/interactive.py` it splits proposal cancellation into `leave_undecided` with a new localized `decision_ended` notice, and replaces the ad-hoc shutdown path with `end_requests`, so a proposal still awaiting the owner's decision when the session ends is abandoned (nothing applied, reason stated) while already-accepted requests are still answered. The added tests extend `tests/test_actions.py` for a once-reported action and add `tests/test_minimum_engine.py` covering an engine at exactly the declared minimum (ordinary start, no compatibility wording, live action, diff, in-session accept, empty-proposal, and end-while-pending cases) plus a one-step-below refusal. No tests were removed or weakened, no secrets or debug artifacts are committed, the wording is English, and the QA/acceptance gates passed. The twelve acceptance criteria are covered by the previously implemented live-action and proposal behaviour together with this shutdown fix, and all are judged pass by the repository test gate.

## Requirements

- AC-1: Starting the session against an engine that reports exactly the declared minimum supported version succeeds: an ordinary session start is shown with no compatibility warning and no refusal, and a sentence sent in that session produces its answer in that session. — judged by the repository test gate.: pass — Covered by `StartAtTheMinimumTest` (stub reports `MIN_ENGINE_VERSION`; normal start, answer returned, no compatibility wording) and by the `interactive.run` start test; QA repository test gate passed.
- AC-2: An engine one version step below the declared minimum is still refused with a message naming the declared minimum and the next action, so the boundary did not move. — judged by the repository test gate.: pass — `OneStepBelowTest` sets the stub one step below the minimum and asserts the request never reaches the engine and the refusal names the minimum; QA passed.
- AC-3: During an answer, the first action appears in the dialog while that answer is still being produced and before the outcome of that action is known. — judged by the repository test gate.: pass — `WholeSessionAtTheMinimumTest` asserts the running action and its target appear before the applied text; QA passed.
- AC-4: When the outcome of that action arrives, the dialog shows the outcome on the same action with the same target, and the action is not listed a second time. — judged by the repository test gate.: pass — Existing in-place settling test in `tests/test_actions.py` plus the minimum-engine whole-session test assert a single settled entry with the same target; QA passed.
- AC-5: With several actions reported during one answer, the dialog lists them in the order reported, and they remain readable in the scrollback after the answer ends. — judged by the repository test gate.: pass — `tests/test_actions.py` ordering and scrollback tests cover this behaviour; QA passed.
- AC-6: An action reported once only appears exactly once, as its final outcome, and no action appears in the dialog that the engine did not report. — judged by the repository test gate.: pass — New `test_an_action_reported_once_appears_once_as_its_outcome` asserts exactly one entry, shown as done, with no 'running'; QA passed.
- AC-7: A proposed change to files appears as a diff in which added and removed lines are distinguishable, and no applied result is shown before it. — judged by the repository test gate.: pass — `WholeSessionAtTheMinimumTest` asserts '+'/'-' diff markers and that the applied text is absent beforehand; QA passed.
- AC-8: Accepting the change inside the session is followed by the engine's outcome shown in the same session, without leaving it. — judged by the repository test gate.: pass — `WholeSessionAtTheMinimumTest` asserts the in-session accept then the applied outcome in the same session; QA passed.
- AC-9: Rejecting the change inside the session leaves it not presented as applied, and the answer continues in the same session. — judged by the repository test gate.: pass — Rejection path covered by the attributed proposal test suite; QA passed.
- AC-10: A file whose change cannot be displayed is shown as a part of the proposal that could not be displayed together with the engine's reason, is not counted as a complete change, and the decision is still requested. — judged by the repository test gate.: pass — Undisplayable-file behaviour covered by the attributed proposal test suite; QA passed.
- AC-11: A proposal that carries no file shows no diff and asks no decision. — judged by the repository test gate.: pass — `NoDecisionForAnEmptyProposalTest` asserts no diff and no decision prompt while the answer continues; QA passed.
- AC-12: While a decision is pending, the scrollback can be read and the input line stays usable, and ending the session at that point leaves nothing presented as applied. — judged by the repository test gate.: pass — The `end_requests`/`abandon_proposal` change abandons a pending proposal with the new `decision_ended` notice and no answer, so nothing is applied; `EndWhileDecisionPendingTest` asserts the readable dialog, accept availability, no applied text and the 'nothing was applied' notice; QA passed.

## Blocking

- none

## Test Removals

- none


