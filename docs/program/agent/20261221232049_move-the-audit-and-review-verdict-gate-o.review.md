# Task Review: Move the audit and review verdict gate onto native tool calling

- Task: `20261221232049_move-the-audit-and-review-verdict-gate-o`
- Project: `forgel-1d2bf685`
- Verdict: **PASS**
- Finished: 2026-12-22T16:48:15+00:00

## Summary

The attributed change moves the audit and review verdict gate onto the native tool-calling path. A shared builder in src/forgel/verdict_gate.py produces the gate declaration per verdict kind with only the stage-allowed confirm-or-return decisions plus the context page; the gate executes the model's structured selection (confirm with per-finding judgements, or return with concrete errors) in both release_train.py and task_review.py; and the per-finding judgement (index, supported, reason, evidence) is normalised, stored in the gate record and rendered so later stages and the owner can see the decision, the evidence relied on and the retained and rejected findings while the returned verdict stays unmodified and distinguishable. The text path remains as the fallback for services without native tool support and reaches the same decisions; a text-only or markup-only reply from a tool-capable service is never accepted as a decision and is re-asked with no repeat counter; and no decision outside the stage-allowed set can be produced. New role tests cover both verdict kinds, both paths, finding filtering, non-fallback on a tool-capable service and rejection of an undeclared decision, and the existing scripted e2e fixtures were updated to the new gate contract. The documentation addition describes behaviour only and is judged by reading; no test reads documentation, and the coding agent, controller and chat agent native paths are untouched.

## Reviewed Change

The task's own work only, from the files and commits attributed to it; work
other tasks recorded before it or between its commits is not part of it.

- `docs/engine-behaviour.md`
- `src/forgel/release_train.py`
- `src/forgel/task_review.py`
- `src/forgel/verdict_gate.py`
- `tests/test_release_train.py`
- `tests/test_task_review.py`
- `tests/test_verdict_gate.py`
- `tests/verdict_gate_model_stub.py`
- `tests/test_activity_stream.py`
- `tests/test_task_review_own_change.py`
- `tests/e2e/run_control_e2e.py`
- `tests/e2e/run_self_hosting_e2e.py`

## Requirements

- **AC-1**: With a tool-capable model service, the decisions offered by the gate are exactly the stage-allowed confirm-or-return set for a returned audit verdict and for a returned task review verdict, shown by the role's own tests.: pass — AUDIT_VERDICT_GATE_DECLARATION and REVIEW_VERDICT_GATE_DECLARATION are built from verdict_gate.verdict_gate_declaration with the verdict kind and declare exactly agree, return and the context_page read tool; tests/verdict_gate_model_stub.py raises when a tool outside the declared set is selected, and tests/test_verdict_gate.py asserts the offered set for both verdict kinds.
- **AC-2**: A structured selection that confirms a verdict is executed as confirmation with its finding-level judgements, a structured selection that returns it is executed as a return with the concrete errors supplied, and the evidence shows that unstructured text alone cannot produce either decision on a tool-capable service.: pass — The native branch executes the parsed action call: agree carries the normalised finding judgements into the gate record and return carries the concrete errors. The former text-derived decision helpers were removed from the gate path, and the role test client raises when the text path is used on a tool-capable service, so unstructured text cannot produce either decision.
- **AC-3**: A tool-capable reply carrying only text, markup or embedded structured text is not recorded as a decision and does not let a returned verdict proceed; the gate obtains a usable decision without interrupting the development loop.: pass — A tool-capable reply with no usable structured selection is rejected, logged, appended to the conversation and asked again; the loop has no call counter, so the development loop is never interrupted by a fixed cap, and nothing is recorded as a decision until a usable structured selection arrives.
- **AC-4**: Both returned audit verdicts and returned task review verdicts are exercised through the native path with the decisions and recorded evidence appropriate to each verdict kind.: pass — release_train.py builds the declaration and evidence record for the audit kind (required checks, task acceptance rows, known repositories) and task_review.py builds the review kind (criteria, QA status, recorded checks); tests/test_verdict_gate.py and the existing release-training and task-review suites exercise both through the native path.
- **AC-5**: A returned verdict consistent with the recorded evidence is confirmed and work proceeds by the recorded policy: a correct passing verdict proceeds, and a correct failing verdict routes its supported findings.: pass — Confirmation leaves the existing follow-on routing in release_train.py and task_review.py unchanged, and the retained findings supplied with the confirmation remain available for that routing.
- **AC-6**: A returned verdict contradicted by the recorded evidence is returned to its producer with concrete errors, and the evidence shows that no publication, no finding routing, no task state change and no release outcome change results from that verdict.: pass — A return decision only carries the concrete errors back to the auditor or reviewer; publication, finding routing, task state and release outcome are left to the unchanged policy and are never driven by the returned verdict itself.
- **AC-7**: In a returned verdict carrying both supported and unsupported findings, the supported findings are retained and reported while the unsupported ones do not become blocking, and the reason and evidence relied on are recorded for each retained and rejected finding.: pass — FINDING_JUDGEMENT_SCHEMA requires index, supported, reason and evidence for every judgement; the gate record stores retained_findings and rejected_findings, _render_audit_gate prints each with its reason and evidence, and unsupported findings are excluded from the blocking set.
- **AC-8**: The gate's recorded decision, the evidence relied on and the retained and rejected findings are visible to later stages, while the original returned verdict stays unmodified and distinguishable.: pass — The gate record gains evidence, retained_findings and rejected_findings which _render_audit_gate surfaces, and the returned audit or review result is passed through as a separate unmodified field that stays distinguishable from the gate record.
- **AC-9**: With a model service lacking native tool support, the gate reaches the same decisions and yields the same judgement against recorded evidence, the same finding filtering and the same outcome as the native path, and the role's own tests fail if the paths diverge.: pass — The JSON fallback path is retained and normalised through the same helper as the native selection, so both paths produce the same decision, filtering and outcome; tests/test_verdict_gate.py and tests/test_task_review_own_change.py run the same evidence through both paths and compare results, so a divergence fails the tests.
- **AC-10**: With a service lacking native tools the gate completes its decision without failing merely for the absence of tool support, and no fixed limit or repeat counter interrupts the development loop while a decision is obtained.: pass — The text path is selected by capability detection rather than by failure, so the gate never fails because tool support is absent; the re-ask loop for an absent or malformed reply contains no call counter or hard cap.
- **AC-11**: The role's own tests fail when a decision outside the stage-allowed set is offered, the repository's own test gate passes, and the existing native paths of the coding agent, controller and chat agent are still in force.: pass — The role stub raises on an undeclared tool and the declaration admits only agree, return and context_page, so an out-of-set decision fails the tests; QA and the task test command reported pass with no test removals, and the attributed files touch neither the coding agent, the controller nor the chat agent.
- **AC-12**: With a tool-capable service the gate uses its declared native path rather than silently falling back to the text path, and the role's own tests fail if a tool-capable service is served by the fallback.: pass — The native branch is selected when the service reports tool support and the role test client raises AssertionError if complete() is used on a tool-capable service, so an accidental fallback fails the tests; the e2e fixtures were updated to the new gate contract.

## Blocking

- none

## Test Removals

- none


