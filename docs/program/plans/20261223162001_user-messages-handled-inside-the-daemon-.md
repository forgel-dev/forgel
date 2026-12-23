# Plan: User messages handled inside the daemon: step-level preemption and chat-agent routing

- Plan: `20261223162001_user-messages-handled-inside-the-daemon-`
- Project: `forgel-1d2bf685`
- Created: 2026-12-23T16:33:25+00:00
- Tasks: 4

## Notes

Product intent:
Replan of the existing release (binding): the release keeps its previous scope and the owner's added requirements below are part of its scope. Every added requirement must be delivered by this plan's tasks within this one release; no separate plan or release is created for them.
Owner added: Keep every existing requirement and task of the current release unchanged. Add one new requirement: remove hard character-based truncation of command output.

- Long command output must reach every role that reads it (QA, the release auditor, the coding agent, failure-context builders and the reviewer) in full or paginated with access to any part of it, including the tail.
- Today long command output (for example a full unit-test run) is cut at a fixed character limit: only the leading characters remain, the tail holding the failure summary is lost, and the full log is discarded, so the audit and QA cannot see why it failed.
- Required behavior: long output is delivered completely (pagination is acceptable as long as no tail is lost); when a command fails, its full output is preserved as an artifact and is available to the reading roles; no hard character truncation exists in command output or observations.
- Tests must verify that the tail of long output reaches the audit, QA and failure context, and must not lock in truncation.
- Documentation must not describe truncation as normal behaviour.
- Inspect and fix every other place where command output or observations are cut by a limit so that the tail is unreachable even page by page.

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

Release description (binding): this existing release is re-planned in place; it keeps its previous scope and covers every requirement added during the replan:
All user-message handlers live inside the daemon: a user message interrupts any agent's background work only after its current step completes (one model call or one tool call, for every agent, not just the coder) without aborting the task, then control passes to the chat agent until it finishes. The chat agent routes the request: answer a question directly, respec a task whose requirements changed (the current task continues afterwards, a queued task stays queued and the coder returns to the current one), replan the release for a change to the current release, and either record an unrelated request on the roadmap while a release has work in progress or start it immediately when there is no current release — covered by unit tests and a real end-to-end run.

Requirements added to this release during the replan:
Keep every existing requirement and task of the current release unchanged. Add one new requirement: remove hard character-based truncation of command output.

- Long command output must reach every role that reads it (QA, the release auditor, the coding agent, failure-context builders and the reviewer) in full or paginated with access to any part of it, including the tail.
- Today long command output (for example a full unit-test run) is cut at a fixed character limit: only the leading characters remain, the tail holding the failure summary is lost, and the full log is discarded, so the audit and QA cannot see why it failed.
- Required behavior: long output is delivered completely (pagination is acceptable as long as no tail is lost); when a command fails, its full output is preserved as an artifact and is available to the reading roles; no hard character truncation exists in command output or observations.
- Tests must verify that the tail of long output reaches the audit, QA and failure context, and must not lock in truncation.
- Documentation must not describe truncation as normal behaviour.
- Inspect and fix every other place where command output or observations are cut by a limit so that the tail is unreachable even page by page.

This is a replan of the current release in place: every existing requirement and task of the release stays untouched, and the plan adds only the one requirement the owner added during this replan — no hard character-based truncation of command output, with the full output (or paged access to any part, including the tail) reaching every role that reads it, the full output of a failed command preserved as an accessible artifact, tests proving the tail reaches QA, audit and failure context while never locking in truncation, documentation that does not describe truncation as normal, and a sweep of every other place where command output or observations are cut so the tail is unreachable even page by page. The added requirement is stated unambiguously by the owner and settled nothing that a recorded owner question answered — the recorded answers (selection-agent signals, daemon lifecycle commands, planner gates, unrelated-request recording) bear on other releases and no assumption was needed here. Ordering rationale: first the execution layer stops cutting output and starts preserving failed-command output as an artifact, because every role reads what that layer returns; then the role-facing consumers (QA, release auditor, reviewer, coding agent, failure-context builders) are verified and fixed to receive the output fully or by pages with the tail reachable; then a declared real-run end-to-end scenario proves the tail arrives in a real run; documentation is corrected last so it describes the delivered behaviour. All work is in the engine repository `main`; the client `code` does not read command output and is not touched.

## Release review findings

task 1 [contradiction]: Task 1 and task 2 both claim the single declared real-run proof of the added requirement and point it at two different declared end-to-end commands. Task 1: Scope "A declared real-run proof that the tail of a long command output reaches the QA report and the release audit evidence", Requirement "A declared real run of the pipeline shows the tail of a long command output reaching the QA report and the release audit's recorded evidence", Acceptance "In the declared real run, a long command output reaches the QA report and the release audit's recorded evidence with its closing failure summary present", Assumption "The declared real-run proof is carried by the existing self-hosting end-to-end run of the pipeline", End-to-end scope `python3 -m forgel.test_wrapper --adapter forgel-e2e -- env FORGEL_MODEL_MODE=script PYTHONPATH=src python tests/e2e/run_self_hosting_e2e.py (whole command)`. Task 2: Outcome "the declared end-to-end set contains a scenario ...", Assumption "this task adds the declared real-run proof and nothing of that correction", End-to-end scope `python3 -m forgel.test_wrapper --adapter forgel-e2e -- env PYTHONPATH=src python tests/e2e/run_control_e2e.py (scenarios: long_output_reaches_reading_roles)`. The same behavior (tail reaching QA and the release audit in a real run) is therefore owned twice in conflicting ways, and task 1 declares an entire end-to-end command as "whole command" instead of naming only the scenarios it affects (task 2's own requirement that a scenario is selectable on its own by name shows the declared set works by named scenarios). Correction: the planner must keep the real-run proof in exactly one task (task 2, which declares the named scenario in the control run), and task 1 must drop the proof from its scope, requirement, acceptance, goal and assumption and from its end-to-end list — or, if task 1 keeps an end-to-end entry for changes it makes, name only the affected scenarios of the command it touches, never the whole command.; task 1 [contradiction]: Task 1 requires the documentation correction that its own non-goal and task 3 assign elsewhere. Task 1 Scope: "Correction of documentation that describes character truncation of command output as normal behaviour"; Requirement: "Documentation that describes command output and observations describes complete delivery or paged access with the tail reachable, and nowhere presents character truncation of command output as normal behaviour"; Acceptance: "The documentation presents command output as complete or paged with the tail reachable and never presents character truncation as normal behaviour". Task 1 Non-goals: "Documentation wording about cutting output — corrected in the later documentation task of this release"; and task 3 is that documentation task, ordered after tasks 0-2. Task 1 therefore cannot satisfy its own acceptance without performing task 3's change, and the same documentation correction is owned by two tasks. Correction: the planner removes the documentation scope item, requirement, acceptance and goal from task 1 so the documentation correction is owned by task 3 alone.; task 2 [contradiction]: Task 2's acceptance includes the wider documentation correction that its own non-goal defers to the separate later documentation task: Acceptance "Review of the documentation text confirms that the new scenario and what it proves are described, and that cutting command output is not presented as normal behaviour", against Non-goal "Correcting project documentation beyond describing the new end-to-end scenario; the wider documentation correction is a separate task of this release" and task 3, which is ordered after task 2 and owns that correction. Task 2 cannot pass this criterion without doing task 3's work. Correction: the planner narrows task 2's acceptance to review of the end-to-end description it adds (the new scenario and what it proves), leaving the statement that truncation is not presented as normal behaviour to task 3.

## Release review

The release review found the set sufficient. Covered requirements: 8.

## Repositories

- none

## Backlog

1. `20261223163325_stop-cutting-command-output-by-character` Stop cutting command output by character limit and keep full output of a failed command
   - repo: main
   - spec: `docs/program/specs/20261223163325_stop-cutting-command-output-by-character.md`
   - summary: Command execution in the engine returns the complete output of any command instead of stopping at a fixed character budget, so no leading-only cut exists in local, sandboxed or wrapped command runs. When a command produces very long output the complete text remains obtainable, either directly or page by page with access to any part of it including the tail, and when a command fails its full output is preserved as a durable artifact that the reading roles can open. Tests prove that the tail of a long output is reachable through the engine's command path and that no execution path silently discards it.

2. `20261223163325_deliver-full-command-output-tail-include` Deliver full command output, tail included, to every role that reads it
   - repo: main
   - spec: `docs/program/specs/20261223163325_deliver-full-command-output-tail-include.md`
   - summary: Every role that reads command output — independent QA, the release auditor, the reviewer, the coding agent and the builders of failure context — receives that output in full or as pages through which any part, including the tail with the failure summary, is reachable, and no character-based cut remains in the material those roles are given or in the observations they receive. Failure context carries the tail of a failed command rather than only its opening. Tests verify that the tail of a long command output reaches QA, the release audit evidence and the failure context, and no test asserts truncation as expected behaviour.

3. `20261223163325_prove-in-a-declared-real-end-to-end-scen` Prove in a declared real end-to-end scenario that long command output reaches the reading roles
   - repo: main
   - spec: `docs/program/specs/20261223163325_prove-in-a-declared-real-end-to-end-scen.md`
   - summary: A deterministic end-to-end scenario is declared and runs in a real session: a command whose output is far longer than any former character limit fails, and the scenario checks that its full output, including the summary at the tail, is available to QA and to the release audit path. The scenario resets its state between runs so its outcome does not depend on order, and it fails if command output is cut again.

4. `20261223163325_describe-complete-command-output-in-the-` Describe complete command output in the project documentation
   - repo: main
   - spec: `docs/program/specs/20261223163325_describe-complete-command-output-in-the-.md`
   - summary: The documentation that currently presents command output as bounded and states that it is truncated is corrected to describe the delivered behaviour: command output is delivered completely, or page by page with every part including the tail reachable, and the full output of a failed command is kept as an artifact for the roles that read it. No other behaviour is documented as truncated, and the correctness of the text is established by review.

