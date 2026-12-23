# Plan: Release auditor, task reviewer, release train, prerelease, adoption, repository-init and dependency roles, watchdog judge, selection agent, quality check and completeness decision get the same native tool declarations and structured execution with JSON/text fallback; each role declares only actions valid at its stage, existing native paths of coding agent, controller and chat agent stay in force, and a real run plus an end-to-end check proves no role falls back to tool markup or fixed JSON when native tools are available and fails on regression.

- Plan: `20261222181437_release-auditor-task-reviewer-release-tr`
- Project: `forgel-1d2bf685`
- Created: 2026-12-22T18:41:52+00:00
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

For every ambiguity these answers settle, cite the recorded question and the owner's own recorded answer in the plan notes; never present such a resolution as your own assumption. Do not ask these questions again.

Scope is the one bounded release on the roadmap: native tool calling for the remaining model-using roles — release auditor, task reviewer, release train, prerelease, adoption, repository-init and dependency roles, watchdog judge, selection agent, quality check and completeness decision — with the JSON/text path kept as fallback and the existing native paths of the coding agent, controller and chat agent left in force (owner request, D-104/D-102, and the recorded decision that no hard limit or retry counter may be introduced, D-085). The shared native-tool foundation and the producer-side roles were delivered in earlier releases, so no foundation task is planned; all work happens in the existing engine repository main and the client repository code is not touched, so no repository is declared or created. Roles are grouped into cohesive work packages by the side of the process they own (audit, review, verification gates, release metadata, runtime decisions, onboarding), ordered so the last-stage judgement roles come first and the real-run plus end-to-end proof comes last, once every role is converted. The ranking the selection agent applies is settled by recorded question q-f651bc460810 and the owner's recorded answer ('Only what is already recorded (fall back when unrecorded)'): the criteria use only the dependencies, continuation and importance information releases and roadmap entries already carry, a criterion that cannot be judged does not decide and the next one applies, and the existing queue order decides when none applies; the task touching the selection agent keeps that behaviour. The end-to-end scenario is deterministic and state-isolated as the binding e2e rules require, and the real-model run is recorded as evidence in that task's report.

## Release review findings

task 6 [defect]: Task 6 requires and accepts a new declared end-to-end scenario that drives all eleven converted roles and turns red on a markup/fixed-JSON fallback (requirement "A declared end-to-end scenario drives all eleven converted roles through the real engine with native tools offered ... and fails when any role answers with tool markup or text-encoded JSON instead of structured calls", acceptance "The declared end-to-end scenario drives all eleven roles ..."), and its assumptions say the new scenario "joins the declared end-to-end set as part of this change". But the task's own end-to-end list names only `run_planner_gates_native_e2e.py` with the three pre-existing scenarios release_requirements_gate, planner_correction_decision and audit_verdict_gate — the planner-facing gate scenarios the non-goals state are not changed — and never names the scenario it adds. Under the binding end-to-end rules QA runs only the named scenarios, so the proof and the regression guard this task owns are never executed in its QA and never enter the release audit's declared set. Correction: name in the task's end-to-end list the command and the exact new scenario this task adds, and drop the scenarios this task does not affect.; task 2 [defect]: Task 2 requirement "A real run with a model that has native tools available is recorded as evidence" and acceptance "A recorded real run with native tools available shows both gates completing their judgement from structured calls" demand a live real-model run inside this conversion task, and its assumption rules out any substitute: "Evidence that no gate falls back requires a run in which the model genuinely has native tools available; a response that only imitates the tool-calling shape cannot prove it." That conflicts with the rest of the set and with the plan notes, which place the real-model run in the final proof task: the plan notes say "the real-model run is recorded as evidence in that task's report" (the last task), task 6 owns the real run for all eleven roles, and tasks 1, 3 and 5 state the opposite treatment (task 3: "The planner's statement that the real-model run and end-to-end proof comes last, after every role is converted, is followed; this task is verified through its repository verification gate only"; task 5: "The real-model run and the end-to-end regression proof covering all converted roles belong to a later verification step"; task 1: "the real-model run and the end-to-end check that proves no converted role falls back ... are the final task of this release"). The criterion is also not producible by the QA stage: token-spending real-model runs are outside the repository gate and run only on explicit request, so the only way it can pass is a report read at review, and the same proof is delivered twice. Correction: state task 2's acceptance over the deterministic checks this task owns — its repository unit checks plus the declared quality_check_verdict and completeness_decision scenarios against the deterministic model stand-in — and leave the live real-model run to the final proof task.

## Release review findings

task 2 [contradiction]: Requirement 2 of the quality-check package and the mirrored completeness requirement say "When the model or service cannot use native tools, or the model answers in text, the quality check still reaches the same judgement through the text path already in force", while the next requirement says "While native tools are available, tool markup or a fixed JSON block written as prose is not accepted as the quality check's judgement" and acceptance states "While native tools are available, tool markup or a fixed JSON block produced as prose is not accepted as the quality check's verdict" and "the quality check reaches its verdict from the structured calls it declared for its stage". A model that answers in prose while native tools are available is exactly the case the fallback requirement says is resolved through the text path, and that is what D-104 forbids. Correction: condition the text path on a model or service that cannot use native tools only, and state that a native-capable model answering without a structured call produces no judgement and is asked again.; task 3 [contradiction]: Requirement "When the model lacks the native facility, or returns no structured action selection, the existing text-based path completes the same release-stage action and reaches the same result without losing capabilities" (mirrored for the prerelease role) lets a native-capable model's free-text answer decide the release-stage action, while the cross-role requirement and acceptance say "native-capable execution must not depend on action markup or fixed text-encoded responses" and "a native-capable model is never served by relying on action markup or fixed text-encoded responses". Correction: drop "or returns no structured action selection" from the fallback condition so the text path serves only a model without the native facility, and state that a native-capable model returning no structured selection is asked again under the existing continuation rules.; task 5 [contradiction]: Requirement "When the model service cannot return structured action calls, or answers without one, each of the three roles still reaches its stage outcome through the existing text-answer path" and acceptance "when the model service cannot return a structured action call or answers without one, the stage outcome is reached through the existing text-answer path" contradict requirement "When the model service can return structured action calls, each of the three roles always selects its action through that capability and never substitutes an action inferred from free text" and acceptance "when structured action calls are available, action selection always goes through that capability and never through inference from free text" / "no action is executed and the answer is reported as unusable". Both cover the same case: a native-capable service answering without a structured call. Correction: limit the text-answer path to a model service that cannot return structured action calls, and state that a service that can return them but answers without one is reported unusable and asked again.

## Release review

Skipped: the plan has blocked tasks that need a decision.

## Repositories

- none

## Backlog

1. `20261222184152_move-the-release-auditor-onto-native-too` Move the release auditor onto native tool calling
   - repo: main
   - spec: `docs/program/specs/20261222184152_move-the-release-auditor-onto-native-too.md`
   - summary: The release auditor declares the actions valid at its stage through the provider's native tool-calling surface and executes the structured calls it returns, keeping the JSON/text answer path as fallback for models and services without tool support, so a release audit no longer depends on the model emitting a fixed JSON shape in free text; the existing native paths of the coding agent, controller and chat agent stay unchanged and no retry counter is added.

   - blocked: the release requirements review failed: the release review failed: model request failed after 1 attempt(s): HTTP 402
2. `20261222184152_move-the-task-reviewer-onto-native-tool-` Move the task reviewer onto native tool calling
   - repo: main
   - spec: `docs/program/specs/20261222184152_move-the-task-reviewer-onto-native-tool-.md`
   - summary: The independent task reviewer declares its stage-allowed review actions as native tools and executes structured tool calls, with the JSON/text path preserved as fallback and the existing native paths left in force, so task review verdicts no longer depend on guessed JSON or tool markup in text.

   - blocked: the release requirements review failed: the release review failed: model request failed after 1 attempt(s): HTTP 402
3. `20261222184152_move-the-quality-check-and-completeness-` Move the quality check and completeness decision onto native tool calling
   - repo: main
   - spec: `docs/program/specs/20261222184152_move-the-quality-check-and-completeness-.md`
   - summary: Both gates that judge a task's checks and whether a release is complete declare their stage-allowed actions as native tools and execute structured calls, keeping the JSON/text fallback and the existing native paths, so neither gate relies on markup or fixed JSON produced as prose.

   - blocked: the release requirements review failed: the release review failed: model request failed after 1 attempt(s): HTTP 402
4. `20261222184152_move-the-release-train-and-prerelease-ro` Move the release train and prerelease roles onto native tool calling
   - repo: main
   - spec: `docs/program/specs/20261222184152_move-the-release-train-and-prerelease-ro.md`
   - summary: The release train and the prerelease role declare the actions valid at their stages through native tool calling and execute structured calls, with the JSON/text path kept as fallback and the existing native paths unchanged, so release preparation and version handling do not depend on text-encoded responses.

   - blocked: the release requirements review failed: the release review failed: model request failed after 1 attempt(s): HTTP 402
5. `20261222184152_move-the-watchdog-judge-and-selection-ag` Move the watchdog judge and selection agent onto native tool calling
   - repo: main
   - spec: `docs/program/specs/20261222184152_move-the-watchdog-judge-and-selection-ag.md`
   - summary: The liveness judge and the selection agent that chooses the next release declare their stage-allowed actions as native tools and execute structured calls with the JSON/text fallback preserved; the selection agent keeps choosing only by the dependency, continuation and importance information already recorded on releases and roadmap entries, falling through to the next criterion and finally to queue order when a criterion cannot be judged.

   - blocked: the release requirements review failed: the release review failed: model request failed after 1 attempt(s): HTTP 402
6. `20261222184152_move-the-adoption-repository-init-and-de` Move the adoption, repository-init and dependency roles onto native tool calling
   - repo: main
   - spec: `docs/program/specs/20261222184152_move-the-adoption-repository-init-and-de.md`
   - summary: The adoption, repository-initialisation and dependency roles declare their stage-allowed actions through the provider's native tool-calling surface and execute structured calls, keeping the JSON/text path as fallback and leaving the existing native paths untouched.

   - blocked: the release requirements review failed: the release review failed: model request failed after 1 attempt(s): HTTP 402
7. `20261222184152_prove-in-a-real-run-and-an-end-to-end-ch` Prove in a real run and an end-to-end check that no converted role falls back to markup or fixed JSON
   - repo: main
   - spec: `docs/program/specs/20261222184152_prove-in-a-real-run-and-an-end-to-end-ch.md`
   - summary: A real run of the converted roles together with a declared end-to-end scenario, deterministic and state-isolated per the binding e2e rules, drives the release auditor, task reviewer, release train, prerelease, adoption, repository-init, dependency, watchdog judge, selection agent, quality check and completeness decision with native tools offered and fails when any of them answers with tool markup or text-encoded JSON instead of structured calls; the real-model run is recorded as evidence in the task report.

   - blocked: the release requirements review failed: the release review failed: model request failed after 1 attempt(s): HTTP 402
