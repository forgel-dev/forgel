# Plan: Product agent, planner, requirements writer, the planner gates that filter review findings and judge specification deviations, and the question-and-answer handling they use declare their stage-allowed actions through the provider's native tool-calling API and execute structured tool calls instead of text markup or guessed JSON, keeping the JSON/text path as a fallback for services without tools; each role covered by its own tests, with no hard limit or retry counter that interrupts the development loop.

- Plan: `20261221230511_product-agent-planner-requirements-write`
- Project: `forgel-1d2bf685`
- Created: 2026-12-21T23:20:49+00:00
- Tasks: 7

## Notes

Owner decisions on your questions (binding):
{
  "question": "q-f651bc460810",
  "agent": "planner",
  "prompt": "By what signals should the selection agent judge the three ranking criteria — dependency, direct continuation of the previous work, and importance of the affected functionality — when several candidates exist?",
  "multi_select": false,
  "declined": false,
  "choices": [
    {
      "label": "Only what is already recorded (fall back when unrecorded)",
      "description": "The criteria use only the dependencies, continuation and importance information that releases and roadmap entries already carry. A criterion that cannot be evaluated from that recorded information does not decide, and the next criterion in the order decides; if none applies, the existing queue order decides."
    }
  ],
  "text": "",
  "own_text": false
}

{
  "question": "q-f043c429db91",
  "agent": "planner",
  "prompt": "In this release, which gates do you mean by \"the planner gates that filter review findings and judge specification deviations\", and what does \"the question-and-answer handling they use\" cover?",
  "multi_select": false,
  "declined": false,
  "choices": [
    {
      "label": "Same two gates plus the audit/review verdict gate",
      "description": "The release requirements gate and the planner's correction decision, and also the gate that judges a returned audit or review verdict against the recorded evidence as the \"gate that judges deviations and filters findings\". Question handling stays the shared owner-question mechanism."
    }
  ],
  "text": "",
  "own_text": false
}

For every ambiguity these answers settle, cite the recorded question and the owner's own recorded answer in the plan notes; never present such a resolution as your own assumption. Do not ask these questions again.

This release is the first recorded roadmap item and binding decision D-104, scoped to the roles that turn an owner request into work: product agent, planner, requirements writer, their planner gates and the shared owner-question handling; the coding agent, controller and chat agent keep their existing native paths unchanged. The owner's recorded answer to question q-f043c429db91 settled which gates are in scope: the release requirements gate and the planner correction decision, plus the gate that judges a returned audit or review verdict against the recorded evidence, and that the question-and-answer handling is the shared owner-question mechanism. Ordering rationale: the shared native declaration and execution layer comes first so every following role builds on one foundation; the shared owner-question declarations come second because the product agent, planner and requirements writer all ask the owner through it; then the three request-shaping roles follow in pipeline order (product agent, planner, requirements writer); the planner gates come next because they review the plan those roles produce; the audit/review verdict gate comes last as the runtime gate over returned verdicts. Every role keeps the JSON/text fallback for services without tool support and no hard limit or retry counter may interrupt the development loop; each role's own tests belong to its task. The remaining model-using roles (auditor, reviewer, release train, prerelease, adoption, repository-init and dependency roles, watchdog judge, selection agent, quality check, completeness decision) and their real-run regression check are the next recorded roadmap release and are deliberately not planned here. All work is in the existing repository main; no new repositories are needed and the client repository is untouched.

## Release review findings

task -1 [completeness]: Tasks 5 and 6 own the same behaviour in two different tasks. Task 5 ("Move the planner gates onto native tool calling") lists the audit/review verdict gate as its third role: scope "Native structured-call declaration and execution for the audit/review verdict gate", requirement "When a judgment about a returned audit or review result involves a model, the verdict gate declares its stage-allowed actions through native structured calls and executes them in order", acceptance "The verdict gate's model-involved judgment uses native declaration and structured calls" and "the declared real end-to-end run ... passes for the three roles". Task 6 ("Move the audit and review verdict gate onto native tool calling") converts the same gate: requirement "The gate that judges a returned audit or task review verdict declares its stage-allowed decisions to a model service through the service's native tool-calling capability". Two tasks claiming one role's conversion produce two conflicting acceptance sets for the same behaviour and leave the plan's own ordering (notes: the audit/review verdict gate comes last as its own task) contradicted. Correction: the planner assigns the audit/review verdict gate to exactly one task and removes it from the other's scope, requirements and acceptance.; task 5 [contradiction]: Task 5 requires a real end-to-end regression proof but declares no affected end-to-end command. Requirement: "A real engine run with a model service offering native structured calls shows that the three roles use native action declaration and structured calls instead of action syntax in prose or fixed action text, and the declared real end-to-end check fails if any of them regresses"; acceptance: "The declared real end-to-end run with a model service offering native structured calls passes for the three roles; a regression that makes any of them emit action syntax in prose or fixed action text instead of native calls fails it"; and the risk note says "without the real end-to-end regression check the work could pass isolated coverage while missing the required behaviour". Its "End-to-end scope" is however "none: proven by unit tests only" (revision history even says the end-to-end command declaration was removed). Under the e2e rules QA runs only the declared scenarios and a unit-test-only task cannot satisfy an acceptance criterion that demands a passing declared end-to-end run, so the task can never be accepted as written. Correction: the planner decides one consistent position for the gate roles in this release — either declare the named e2e command and the scenarios that exercise them, or remove the end-to-end requirement and acceptance from task 5 and leave that proof to the release that owns the real-run regression check.; task -1 [contradiction]: Tasks 3 and 4 contradict each other about the end-to-end surface the same shared scripted self-hosting run covers. Task 4 (requirements writer) declares an affected end-to-end command: "python3 -m forgel.test_wrapper --adapter forgel-e2e -- env FORGEL_MODEL_MODE=script PYTHONPATH=src python tests/e2e/run_self_hosting_e2e.py (whole command)" and assumes "The full self-hosting run exercises the whole work flow, including the requirements writer's step". Task 3 (planner) declares "End-to-end scope: none: proven by unit tests only" and states in its assumptions that "The declared end-to-end runs drive the planner on a model service that reports no tool support, so this task's native path is proven by the planner's own checks". The self-hosting run exercises planning as well, so whether that command's model reports tool support cannot be both the reason the run is unaffected by moving a role onto native tool calling (task 3) and the reason it is declared as affected (task 4). Correction: the planner checks the declared e2e scenarios once and states for tasks 3 and 4 the same truthful scope — the same command with only the scenarios the change actually touches, or none for both when the scripted run reports no tool support.

## Release review

The release review found defects in the set:
- task -1 [completeness]: Tasks 5 and 6 own the same behaviour in two different tasks. Task 5 ("Move the planner gates onto native tool calling") lists the audit/review verdict gate as its third role: scope "Native structured-call declaration and execution for the audit/review verdict gate", requirement "When a judgment about a returned audit or review result involves a model, the verdict gate declares its stage-allowed actions through native structured calls and executes them in order", acceptance "The verdict gate's model-involved judgment uses native declaration and structured calls" and "the declared real end-to-end run ... passes for the three roles". Task 6 ("Move the audit and review verdict gate onto native tool calling") converts the same gate: requirement "The gate that judges a returned audit or task review verdict declares its stage-allowed decisions to a model service through the service's native tool-calling capability". Two tasks claiming one role's conversion produce two conflicting acceptance sets for the same behaviour and leave the plan's own ordering (notes: the audit/review verdict gate comes last as its own task) contradicted. Correction: the planner assigns the audit/review verdict gate to exactly one task and removes it from the other's scope, requirements and acceptance.
- task 5 [contradiction]: Task 5 requires a real end-to-end regression proof but declares no affected end-to-end command. Requirement: "A real engine run with a model service offering native structured calls shows that the three roles use native action declaration and structured calls instead of action syntax in prose or fixed action text, and the declared real end-to-end check fails if any of them regresses"; acceptance: "The declared real end-to-end run with a model service offering native structured calls passes for the three roles; a regression that makes any of them emit action syntax in prose or fixed action text instead of native calls fails it"; and the risk note says "without the real end-to-end regression check the work could pass isolated coverage while missing the required behaviour". Its "End-to-end scope" is however "none: proven by unit tests only" (revision history even says the end-to-end command declaration was removed). Under the e2e rules QA runs only the declared scenarios and a unit-test-only task cannot satisfy an acceptance criterion that demands a passing declared end-to-end run, so the task can never be accepted as written. Correction: the planner decides one consistent position for the gate roles in this release — either declare the named e2e command and the scenarios that exercise them, or remove the end-to-end requirement and acceptance from task 5 and leave that proof to the release that owns the real-run regression check.
- task -1 [contradiction]: Tasks 3 and 4 contradict each other about the end-to-end surface the same shared scripted self-hosting run covers. Task 4 (requirements writer) declares an affected end-to-end command: "python3 -m forgel.test_wrapper --adapter forgel-e2e -- env FORGEL_MODEL_MODE=script PYTHONPATH=src python tests/e2e/run_self_hosting_e2e.py (whole command)" and assumes "The full self-hosting run exercises the whole work flow, including the requirements writer's step". Task 3 (planner) declares "End-to-end scope: none: proven by unit tests only" and states in its assumptions that "The declared end-to-end runs drive the planner on a model service that reports no tool support, so this task's native path is proven by the planner's own checks". The self-hosting run exercises planning as well, so whether that command's model reports tool support cannot be both the reason the run is unaffected by moving a role onto native tool calling (task 3) and the reason it is declared as affected (task 4). Correction: the planner checks the declared e2e scenarios once and states for tasks 3 and 4 the same truthful scope — the same command with only the scenarios the change actually touches, or none for both when the scripted run reports no tool support.

## Repositories

- none

## Backlog

1. `20261221232049_extend-the-shared-native-tool-calling-la` Extend the shared native tool-calling layer to single-shot decision roles
   - repo: main
   - spec: `docs/program/specs/20261221232049_extend-the-shared-native-tool-calling-la.md`
   - summary: The shared tool-calling layer lets any model-using role declare its stage-allowed actions through the provider's native tool-calling API and execute the structured call it returns, falling back to the existing JSON/text path when the service does not support tools; no hard limit or retry counter interrupts the loop. This is the foundation the request-shaping roles and gates build on.

   - blocked: the release review correction returned no respec changes
2. `20261221232049_give-the-shared-owner-question-mechanism` Give the shared owner-question mechanism native tool declarations
   - repo: main
   - spec: `docs/program/specs/20261221232049_give-the-shared-owner-question-mechanism.md`
   - summary: The shared question-and-answer mechanism used by the product agent, planner and requirements writer declares a question through the native tool API with its options and optional multi-select, executes the structured call, records the owner's answer and resumes the asking role from it, keeping the text/JSON fallback.

   - blocked: the release review correction returned no respec changes
3. `20261221232049_move-the-product-agent-onto-native-tool-` Move the product agent onto native tool calling
   - repo: main
   - spec: `docs/program/specs/20261221232049_move-the-product-agent-onto-native-tool-.md`
   - summary: The product agent declares its allowed actions — updating the product description, sizing a request by volume and raising an owner contradiction question — through the native tool-calling API and executes structured tool calls instead of text markup or guessed JSON, with the text fallback kept when tools are unavailable.

   - blocked: the release review correction returned no respec changes
4. `20261221232049_move-the-planner-onto-native-tool-callin` Move the planner onto native tool calling
   - repo: main
   - spec: `docs/program/specs/20261221232049_move-the-planner-onto-native-tool-callin.md`
   - summary: The planner declares its allowed stage actions through the native tool-calling API and executes the structured tool calls it returns, including asking the owner a clarifying question, instead of emitting markup or guessed JSON in text, with the text fallback kept when tools are unavailable.

   - blocked: the release review correction returned no respec changes
5. `20261221232049_move-the-requirements-writer-onto-native` Move the requirements writer onto native tool calling
   - repo: main
   - spec: `docs/program/specs/20261221232049_move-the-requirements-writer-onto-native.md`
   - summary: The requirements writer declares its allowed stage actions through the native tool-calling API and executes structured tool calls instead of text markup or guessed JSON, keeping the text fallback for services without tool support.

   - blocked: the release review correction returned no respec changes
6. `20261221232049_move-the-planner-gates-onto-native-tool-` Move the planner gates onto native tool calling
   - repo: main
   - spec: `docs/program/specs/20261221232049_move-the-planner-gates-onto-native-tool-.md`
   - summary: The release requirements gate and the planner's correction decision declare their stage-allowed actions through the native tool-calling API and execute structured tool calls when judging the plan and its findings, instead of emitting markup or guessed JSON, with the text fallback kept.

   - blocked: the release review correction returned no respec changes
7. `20261221232049_move-the-audit-and-review-verdict-gate-o` Move the audit and review verdict gate onto native tool calling
   - repo: main
   - spec: `docs/program/specs/20261221232049_move-the-audit-and-review-verdict-gate-o.md`
   - summary: The gate that judges a returned audit or review verdict against the recorded evidence declares its allowed decisions through the native tool-calling API and executes structured tool calls instead of text markup or guessed JSON, keeping the text fallback for services without tool support.

   - blocked: the release review correction returned no respec changes
