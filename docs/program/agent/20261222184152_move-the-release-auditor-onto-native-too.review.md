# Task Review: Move the release auditor onto native tool calling

- Task: `20261222184152_move-the-release-auditor-onto-native-too`
- Project: `forgel-1d2bf685`
- Verdict: **PASS**
- Finished: 2026-12-22T20:25:44+00:00

## Summary

The change moves the release auditor's native path onto declared actions only: inside the native audit loop a reply without structured calls is no longer parsed as a free-text verdict, page request or review request but re-asked with a reminder that text answers are not accepted while native tools are available, and unknown, disallowed or malformed calls are now grouped with the non-submit calls so their failed results are returned to the model. The plain text audit path, the audit result contract, the auditor's diff-splitting and finding re-verification, and the already converted roles are untouched, and no retry counter or limit was added. New unit tests and the extended real-engine release-audit e2e assert the auditor's declared action set, the refusal of text verdicts, ordered execution of returned calls with the failed result fed back, and the verdict coming from submit_audit; the recorded environment e2e and task test command passed. Documentation is updated at behaviour level and no test reads it.

## Reviewed Change

The task's own work only, from the files and commits attributed to it; work
other tasks recorded before it or between its commits is not part of it.

- `docs/engine-behaviour.md`
- `src/forgel/release_train.py`
- `tests/e2e/run_planner_gates_native_e2e.py`
- `tests/test_release_train.py`

## Requirements

- **AC-1**: A release audit against a model interface that supports native structured calls offers exactly the actions valid at the release audit stage, and an audit in which a returned call's result is returned to the model reaches its final verdict through structured calls.: pass — The auditor declares AUDIT_DECLARATION unchanged; test_the_auditor_declares_exactly_its_stage_actions asserts the reported tool specs equal AUDIT_DECLARATION.tool_specs() with context_page, review_chunk and submit_audit. The e2e checks declaration_tools(AUDIT_DECLARATION), tool_choice 'auto' and that the context_page result carrying the release id is fed back before submit_audit produces the verdict.
- **AC-2**: An unknown, disallowed or malformed auditor call produces a failed result returned to the model while the audit still reaches a final verdict, with nothing in the run showing a repeat counter or hard limit cutting the development cycle.: pass — Entries with action None (malformed or unknown) now fall into the non-submit group so their failure results are returned; the e2e returns a disallowed write_file call plus a context_page call, checks 'call failed' and the action name in the first result and that both results are returned in order, then reaches the final verdict. No new limit or counter was introduced; the existing corrections value is only logged.
- **AC-3**: With native structured calls available, an auditor reply carrying action syntax in prose or a fixed structured answer in free text is not taken as the verdict; the auditor asks again, and the verdict comes from a declared structured call.: pass — The _parse_audit, _page_request and _review_request branches were removed from the native turn; any reply without structured calls is re-asked with a reminder stating text verdicts or tool requests are not accepted while native tools are available. Covered by new unit tests and by the e2e probe sending action syntax plus a fixed FAIL audit in text, verifying the re-ask echoes the probe.
- **AC-4**: With a model or service that cannot call declared actions, or with answers supplied from outside the product, the same release audit reaches the same verdict, findings and coverage as the native path reaches.: pass — Only the native audit turn was changed; the plain-text answer path and its parsing helpers are unchanged, and the recorded environment and task e2e runs exercising the offline path passed.
- **AC-5**: The audit result a release audit records keeps its existing meaning — pass or fail verdict, summary, findings with their kinds, severities, suggested actions and any resulting work, and coverage — on both the native and the plain text path.: pass — submit_audit parsing, _parse_audit and the stored audit record shape are untouched; the tests still assert the recorded verdict, findings and calls on both paths.
- **AC-6**: The coding agent, the controller and the chat agent still declare and execute their actions natively exactly as before, with no behaviour change observed in those roles.: pass — No code for those roles appears in the attributed diff; their native paths are unmodified.
- **AC-7**: Checks exist and pass that cover the auditor's declared action set, execution of structured calls with results returned, failure of an unknown or disallowed call, refusal of a free-text imitation while native calls are available, and the plain text fallback, and any of them fails when the corresponding behaviour is broken.: pass — tests/test_release_train.py gains tests for the declared action set, ordered execution with results returned, the failed result for an unknown or disallowed call, the refusal of a text verdict with a re-ask, and the unchanged plain text fallback; the task test command passed.
- **AC-8**: The declared real release-audit runs are green with the converted auditor and turn red when the auditor stops declaring its native actions or stops executing structured calls.: pass — run_audit_verdict_gate in tests/e2e/run_planner_gates_native_e2e.py adds four checks (stage action set, refusal of text imitation, ordered execution with failed result and page fed back, verdict from submit_audit) that fail if declaration or execution regresses; the recorded environment e2e passed (exit 0).
- **FR-1**: When a release audit starts, the release auditor offers the model provider exactly the actions that are valid at the release audit stage — producing the audit verdict with its summary, findings and coverage — and no action belonging to another role's stage, through the provider's native structured-call capability.: pass — AUDIT_DECLARATION is the declaration used by the auditor; tests and e2e assert the exact declared set and that a disallowed write_file call is rejected.
- **FR-2**: The release auditor executes the structured calls the model returns, returns each call's result into the audit conversation, and continues until a final audit verdict is produced.: pass — The structured execution loop is intact and now also carries failure results; the e2e verifies both results are fed back before the verdict.
- **FR-3**: A call naming an action that is unknown, disallowed or malformed receives a failed result returned to the model, and the audit continues to its final judgment; no hard limit, retry counter or other interruption of the development cycle is introduced.: pass — The non-submit grouping now includes calls with no resolved action, so their failed results are returned; no limit or counter was added.
- **FR-4**: While native structured calls are available, an answer that carries action syntax in prose or a fixed structured answer written in free text is not accepted as the auditor's verdict: the verdict is taken from the declared structured call, and the auditor asks the model again otherwise.: pass — Free-text verdict, page and review branches were removed from the native turn and replaced by a re-ask reminder; covered by the unit tests and the e2e.
- **FR-5**: When the model or service does not support structured calls, or when model answers are supplied from outside the product, the release auditor reaches the same audit outcome through the plain text answer path, with the same verdict, summary, findings and coverage as on the native path.: pass — The plain text path is untouched; the offline e2e and unit fallback tests pass.
- **FR-6**: The existing native behaviour of the coding agent, the controller and the chat agent is left in force and unaltered.: pass — Those roles are not in the attributed diff.
- **FR-7**: The release auditor's declaration of stage-valid actions, execution of structured calls with their results returned, handling of a failed call, refusal of a free-text imitation while native calls are available, and plain text fallback are covered by checks that fail when any of them regresses.: pass — Covered by the new unit tests and the e2e checks; the recorded task test command and environment e2e passed.
- **FR-8**: The release audit is exercised through the real engine against a model interface that supports native structured calls, proving that the release auditor declares its stage actions natively and returns its verdict from structured calls rather than from action markup or a fixed structured answer in free text, and the exercise turns red if that behaviour regresses.: pass — run_audit_verdict_gate drives the real engine against the native tool service, asserts the declaration and refusal, and requires the verdict to come from submit_audit.
- **Non-goals and scope**: no change to the other remaining roles, the audit rules, the auditor's diff-splitting and finding re-verification, the audit verdict gate, or the client repository.: pass — The attributed diff touches only the native audit turn, its tests, the e2e coverage and behaviour documentation; the verdict gate product code and other roles are unchanged.
- **Documentation rules (D-106, D-109, D-123)**: documentation states behaviour and stable interfaces, is judged by reading, and no test or guard reads a documentation file.: pass — docs/engine-behaviour.md gains a behaviour-level paragraph and one acceptance bullet consistent with the implemented behaviour and carrying no volatile implementation detail; no test reads the document.
- **Commit hygiene (D-097, D-104, D-105)**: include every file the task needs, exclude unrelated, temporary, debug or generated files, and remove no test without an allowed justification.: pass — Attributed files are the source, unit tests, e2e and documentation the change needs; no test removals were detected.

## Blocking

- none

## Test Removals

- none


