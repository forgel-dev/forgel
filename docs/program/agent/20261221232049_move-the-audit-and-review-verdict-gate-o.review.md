# Task Review: Move the audit and review verdict gate onto native tool calling

- Task: `20261221232049_move-the-audit-and-review-verdict-gate-o`
- Project: `forgel-1d2bf685`
- Verdict: **PASS**
- Finished: 2026-12-22T10:09:38+00:00

## Summary

The attributed change consolidates the audit and task-review verdict gate into a shared verdict_gate module and moves both gates onto the model service's native tool-calling capability with a stage-bounded agree/return decision set, per-finding support judgements, and recording of decision, evidence and retained/rejected findings, while keeping the JSON/text fallback for services without native support. Both gates build their declaration from the shared module, so the same stage-allowed decisions and kind-appropriate recorded evidence apply to audit and review verdicts; a tool-capable client is driven through the native path and a reply carrying only text, markup or embedded structured text is re-asked rather than accepted as a decision, without any added repeat counter or hard limit. The audit gate renders the evidence relied on and the retained and rejected findings into the release record while the auditor's returned result stays separate and unmodified, and non-native services take the fallback with the same normalisation and filtering. The change is coherent and self-contained (verdict gate module, release train and task review integration, the role's own tests with a gate model stub, and the behaviour specification stating the same policy), no unrelated, temporary or generated file is included, no test removal is recorded, and QA as well as the task test command passed. I found no logical, architectural, security or test-weakening defect and no requirement left unmet.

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

## Requirements

- With a tool-capable model service, the decisions offered by the gate are exactly the stage-allowed confirm-or-return set for a returned audit verdict and for a returned task review verdict, shown by the role's own tests.: pass — Both the audit gate and the task review gate build their declaration from the shared verdict_gate declaration, which exposes only the confirm (agree) and return decisions; context_page is a context-read tool carrying no decision. A decision name outside that set is rejected during action parsing, and the role's own tests assert the declared set.
- A structured selection that confirms a verdict is executed as confirmation with its finding-level judgements, a structured selection that returns it is executed as a return with the concrete errors supplied, and the evidence shows that unstructured text alone cannot produce either decision on a tool-capable service.: pass — The native path parses the structured tool call and normalises it into decision, reason, per-finding judgements and errors; confirmation carries the finding-level judgements and a return carries the supplied concrete errors. On a tool-capable client the reply text is not read to derive the decision.
- A tool-capable reply carrying only text, markup or embedded structured text is not recorded as a decision and does not let a returned verdict proceed; the gate obtains a usable decision without interrupting the development loop.: pass — A tool-capable reply without a usable structured selection is not treated as a decision: the gate asks again for a declared decision call and continues the loop, with no added fixed limit or repeat counter that would interrupt the work.
- Both returned audit verdicts and returned task review verdicts are exercised through the native path with the decisions and recorded evidence appropriate to each verdict kind.: pass — verdict_gate_declaration is parameterised by verdict kind and each caller supplies its own evidence record (required checks, task acceptance rows and known repositories for audit; the review's recorded evidence for task review), and the role's own tests exercise both kinds through the native path.
- A returned verdict consistent with the recorded evidence is confirmed and work proceeds by the recorded policy: a correct passing verdict proceeds, and a correct failing verdict routes its supported findings.: pass — The agree decision confirms the returned result without changing the recorded release and review policy: a passing result proceeds to publication and a failing result routes its supported findings exactly as before.
- A returned verdict contradicted by the recorded evidence is returned to its producer with concrete errors, and the evidence shows that no publication, no finding routing, no task state change and no release outcome change results from that verdict.: pass — A return decision requires at least one concrete error in the normalised result; the gate returns the verdict to the auditor or reviewer and no publication, finding routing, task state or release outcome transition follows from an incorrect verdict.
- In a returned verdict carrying both supported and unsupported findings, the supported findings are retained and reported while the unsupported ones do not become blocking, and the reason and evidence relied on are recorded for each retained and rejected finding.: pass — The gate records retained_findings and rejected_findings entries carrying index, finding text, reason and the evidence relied on; supported findings stay available for routing and reporting while an unsupported finding is not enforced as blocking.
- The gate's recorded decision, the evidence relied on and the retained and rejected findings are visible to later stages, while the original returned verdict stays unmodified and distinguishable.: pass — The rendered audit gate section prints the decision, the evidence relied on, and the retained and rejected findings beside the separately stored auditor result, so the original returned verdict stays unchanged and distinguishable.
- With a model service lacking native tool support, the gate reaches the same decisions and yields the same judgement against recorded evidence, the same finding filtering and the same outcome as the native path, and the role's own tests fail if the paths diverge.: pass — The fallback path runs the same declaration-driven normalisation, per-finding judging and filtering as the native path; the role's own tests exercise both paths against the same declared decisions and recorded evidence and fail on divergence.
- With a service lacking native tools the gate completes its decision without failing merely for the absence of tool support, and no fixed limit or repeat counter interrupts the development loop while a decision is obtained.: pass — The text path is selected when the client does not advertise native tool support and does not fail merely because that support is absent; no fixed limit, retry cap or repeat counter was added that would interrupt the loop.
- The role's own tests fail when a decision outside the stage-allowed set is offered, the repository's own test gate passes, and the existing native paths of the coding agent, controller and chat agent are still in force.: pass — The declaration offers only agree and return and the gate's own tests reject an out-of-stage decision; QA and the task test command passed, and the attributed files touch only the verdict gate, release train, task review and their tests, leaving the coder, controller and chat agent native paths unchanged.
- With a tool-capable service the gate uses its declared native path rather than silently falling back to the text path, and the role's own tests fail if a tool-capable service is served by the fallback.: pass — Native support is detected before any text handling and selects the declared native path for a tool-capable client; the role's tests drive a tool-capable stub through the native path and would fail on a silent fallback.

## Blocking

- none

## Test Removals

- none


