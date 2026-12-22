# Release audit 20261221230435498366_product-agent-planner-requirements-writer-the-pl

- Round: 1
- Verdict: fail
- At: 2026-12-22T04:16:44+00:00

## Release scope

The whole recorded request.

## Summary

Release scope: "Native tool calling for the roles that turn an owner request into work" (bounded_scope empty, so the release request is the scope), narrowed by the owner's recorded answer q-f043c429db91 to the product agent, planner, requirements writer, the release requirements gate, the planner's correction decision, the audit/review verdict gate, and the shared owner-question mechanism, each with tests, the JSON/text fallback kept and no new hard limit. The later roadmap items (native tool calling for the remaining model-using roles with a real-run regression check, user messages in the daemon, SDK, Forgel Code, new Telegram bot) are recorded for later releases and were kept out of this judgement.

Delivered: seven reviewed tasks (0 shared decision layer, 1 owner-question mechanism, 2 audit/review verdict gate, 3 release requirements gate + planner correction decision, 4 planner, 5 product agent, 6 requirements writer) map one-to-one onto the request and the owner's answer; every changed file is attributed to a reviewed task; the internal alpha version 0.16.0-alpha.7 is the correct pre-publication state. Role decisions were checked against the owner's real conversation: no invented owner decision and no unanswered or declined question was substituted.

Why it fails (blocking):
- the recorded unit run of the main repository exited 1 (run_results unit index 1);
- the declared e2e run run_release_session_e2e.py exited 1: release_lifecycle fails because the second and third planned tasks ("Add the keybinding editor", "Add the help screen") end failed with their checks and independent review never run;
- the requirements writer now re-raises any declined requirements-writer question of the whole project, so one declined owner question permanently stops planning of every later release;
- the review verdict gate returns a deterministic decision for model services without native tools, so the model judgement of findings is never made there, while the audit gate in the same release does make it through the text path: the JSON/text fallback required by the request is unreachable for this gate;
- the shared native decision loop tells a role with no declared decision actions to "call one of the declared decision actions", and the tool-markup retry offers plain text while a decision-only role rejects plain text; with no counter this can spin the role indefinitely.

Non-blocking: question-object misdetection in the shared question module, loose validation and missing preemption checkpoints in the verdict gate, e2e assertions weaker than the checks they are named for, and duplicated research action schemas between planner and requirements writer. Plan-time coverage was stale (verdict fail, tasks 5/6 conflict, "no e2e for the gates"); the delivered plan resolved the task conflict (task 2 owns the verdict gate, task 3 the planner gates) and task 3 delivered a real-engine e2e for the three gates that passes; the coverage below is corrected accordingly.

## Findings

- [major] [code_defect] main: The audit's recorded unit run of the main repository exited with code 1, so the repository unit gate is not green for this change set. — Find the failing unit test of the full suite and repair the product behaviour or the test's premise, without weakening any test.
- [major] [code_defect] main: The declared end-to-end run run_release_session_e2e.py failed (exit 1): scenario release_lifecycle ends its second and third planned tasks as failed with their checks and independent review never run. — Repair the regression that stops later planned tasks in the release session and keep the declared scenario as the regression guard.
- [major] [code_defect] main: write_task_spec raises SpecQuestion on any declined requirements-writer question of the whole project, not only those of the current planning session, so one declined question permanently stops planning. — Scope the declined lookup to the current planning session or to questions delivered to this stage, mirroring the answered lookup.
- [major] [code_defect] main: The review verdict gate short-circuits to a deterministic decision for every model service without native tool support, so the model judgement of the returned review's findings never runs there. — Let the review gate judge findings on both native and text-only services, as the audit gate does.
- [major] [code_defect] main: The shared native decision loop sends retry instructions that contradict the role's declared actions: a role with no decision actions is told to call one, and a decision-only role is offered plain text it will reject. — Choose the retry wording from whether decision actions are declared and whether plain text is accepted.
- [minor] [code_defect] main: The shared question module treats any answer object carrying a question or questions field as an owner-question request even when it names a different action. — Treat an object as a question request only when its action is the question action or no action is named.
- [minor] [code_defect] main: The verdict gate accepts non-concrete errors, accepts finding judgements outside the returned verdict when it carries no findings, and sizes finding indexes inconsistently when a malformed finding is skipped. — Accept only non-empty string errors, validate the index against the real finding count including zero, and use one index scheme for findings and judgements.
- [minor] [code_defect] main: The verdict gate's native and text loops carry no preemption checkpoint, unlike the shared role-decision loops. — Add preemption checkpoints around model turns and tool executions in the gate loops.
- [minor] [code_defect] main: Two end-to-end checks assert behaviour they do not exercise: the planner correction scenario returns a single call, and the audit gate scenario never tries an unsupported finding or inspects retained and rejected findings. — Return at least two calls in the planner correction turn and assert both results are fed back in order; add an unsupported finding to the audit gate scenario and assert it does not block and is recorded as rejected with the evidence relied on.
- [minor] [code_defect] main: The native research action schemas are duplicated verbatim in the planner and in the requirements writer, so the two stage declarations can drift apart. — Keep one shared definition of the research action schemas that both stage declarations use.

## Audit verdict gate

- Decision: agree
- Reason: The fail verdict rests on evidence the record confirms: unit run index 1 exited 1, the declared release-session e2e exited 1 with the second and third planned tasks failed and unchecked, and each blocking code finding (unscoped declined-question lookup in write_task_spec, the review gate's non-native short-circuit that leaves the JSON/text path dead, contradictory retry wording in _run_native_decision) is verifiable in the diff and inside the release's owner-narrowed scope.
