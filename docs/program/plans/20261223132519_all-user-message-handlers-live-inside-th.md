# Plan: All user-message handlers live inside the daemon: a user message interrupts any agent's background work only after its current step completes (one model call or one tool call, for every agent, not just the coder) without aborting the task, then control passes to the chat agent until it finishes. The chat agent routes the request: answer a question directly, respec a task whose requirements changed (the current task continues afterwards, a queued task stays queued and the coder returns to the current one), replan the release for a change to the current release, and either record an unrelated request on the roadmap while a release has work in progress or start it immediately when there is no current release — covered by unit tests and a real end-to-end run.

- Plan: `20261223132519_all-user-message-handlers-live-inside-th`
- Project: `forgel-1d2bf685`
- Created: 2026-12-23T13:50:07+00:00
- Tasks: 6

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
  "question": "q-c0c4bc127209",
  "agent": "planner",
  "prompt": "When a current release exists but no work is going on (planned but never started, paused, or between its tasks), what must happen to a new unrelated owner request?",
  "multi_select": false,
  "declined": false,
  "choices": [
    {
      "label": "Recorded whenever a release is current",
      "description": "Any current release — running, planned, paused or between tasks — means a new unrelated request is recorded on the roadmap; only when no release is current is it handed straight to sizing and planning."
    }
  ],
  "text": "",
  "own_text": false
}

For every ambiguity these answers settle, cite the recorded question and the owner's own recorded answer in the plan notes; never present such a resolution as your own assumption. Do not ask these questions again.

This release delivers the recorded roadmap item "User messages handled inside the daemon: step-level preemption and chat-agent routing" in the engine repository `main` only: routing, preemption and message handling live in the daemon, and the Forgel Code client already sends messages and renders replies, so no client change is in scope. The recorded owner answer to question q-c0c4bc127209 ("When a current release exists but no work is going on ... what must happen to a new unrelated owner request?") settles the routing boundary: the owner chose "Recorded whenever a release is current" — any current release, running, planned, paused or between its tasks, means a new unrelated request is recorded on the roadmap; only when no release is current is it handed straight to sizing and planning. Task 5 carries exactly this rule, and the rest of the plan keeps it intact. Reading of that same answer: a finished or stopped release is not a current release. The other recorded question, q-f651bc460810, concerns the selection agent's ranking signals and does not touch any behaviour planned here. Ordering: preemption at the step boundary for every agent comes first because nothing else can be observed without it; the chat agent's answer-and-route role comes next because every branch depends on it; then the three independent routing branches (task respec, current-release replan, unrelated-request recording vs immediate start); the real end-to-end run comes last because it proves all behaviours together. Part of this machinery already exists in the engine, so tasks are framed as delivering and completing the behaviour (closing gaps against the requirements) rather than duplicating it, and no existing test may be weakened.

## Release review findings

task 0 [defect]: The task changes behaviour covered by declared end-to-end scenarios, yet declares no end-to-end scope: its End-to-end scope says "none: proven by unit tests only" and its assumptions say "The real interactive end-to-end proof for a message taken up at a step boundary and for another agent role belongs to another task of this release". The environment contract already declares the scenarios owner_message_step_boundary and owner_message_other_agent (environment.yaml e2e_scenarios, cited in spec:5 evidence), which cover exactly the step boundary for the coding agent and for another agent that this task changes. Per the binding rule, a task that changes behaviour covered by a declared scenario must name that command in its e2e list and, inside it, only the scenarios it affects. Correction: declare the declared run command with the scenarios owner_message_step_boundary and owner_message_other_agent.; task 1 [defect]: The task changes the behaviour of a message taken up mid-work — control passes to the chat agent, which answers it and returns the answer to the sender — yet its End-to-end scope is "none: proven by unit tests only" and its assumption states "this task declares no end-to-end command and is proven by the repository's unit suite". That behaviour is covered by the already declared scenario owner_message_step_boundary ("a message arriving during a coding step is answered after that step and before the next one"), which task 5 relies on. Per the binding rule the task must name the declared command and only the scenarios it affects, as tasks 2 and 4 do. Correction: declare the declared run command with the scenarios it affects (owner_message_step_boundary).; task 3 [defect]: The task changes routing of an owner message that changes the current release into a confined replan, behaviour covered by the already declared scenario owner_message_confined_replan, yet its End-to-end scope is "none: proven by unit tests only" and its constraints state "this task ... contributes no end-to-end scenario". Tasks 2 and 4 in the same set do declare the command with their affected scenarios (owner_message_task_respec; owner_message_roadmap_request, owner_message_new_request), so the set is inconsistent. Correction: declare the declared run command with the scenario owner_message_confined_replan.; task 3 [defect]: Internal contradiction between two requirements of the same specification. Requirement: "tasks of that release that were not completed are recorded as replaced by the new plan and receive no further work" (the task running when the release-change message arrives is by definition not completed). Requirement and acceptance: "When the message arrives while background work is running ... the work is suspended while the message is handled, is neither abandoned nor restarted, and resumes from the step it reached after the reply." As written, the suspended work both receives no further work and resumes from the step it reached. Correction: state one observable outcome — either the unfinished running task is replaced and the release continues with the tasks of the new plan (with the work done so far carried into the new plan), or the running task is kept and resumes from the step it reached.; task 5 [completeness]: The task's e2e list names exactly six scenarios (owner_message_step_boundary, owner_message_other_agent, owner_message_task_respec, owner_message_confined_replan, owner_message_roadmap_request, owner_message_new_request), while its acceptance requires the run to show the unrelated-request boundary for a current release that is planned but not started, paused, or between its tasks, and for no current release after a finished or stopped release; its own assumptions state those cases have no named scenario today and that "whether the additions land in the existing scenarios or in new named ones is a reversible detail left to the implementer". If the implementer adds new named scenarios, the task's declared e2e list does not name them and the scenarios declared for this task never exercise the new boundary cases; the acceptance cannot be met by the declared list as written. Correction: name the new scenarios (or state that all cases are added inside the named scenarios) in the e2e list, and record the affected scenario names in the declared set accordingly.

## Release review

The release review found the set sufficient. Covered requirements: 15.

## Repositories

- none

## Backlog

1. `20261223135007_preempt-any-agent-s-background-work-only` Preempt any agent's background work only at a step boundary inside the daemon
   - repo: main
   - spec: `docs/program/specs/20261223135007_preempt-any-agent-s-background-work-only.md`
   - summary: Deliver the foundation: every user-message handler lives inside the daemon's main loop, and a user message that arrives while background work is running is taken up only after the current step completes — one model call or one tool call — for every agent, not only the coding agent, without aborting the task; once the message has been handled the interrupted work resumes from the step it reached. Unit tests cover the step boundary across several agent roles and the order in which messages are taken up while a task is still running.

2. `20261223135007_route-a-taken-up-message-through-the-cha` Route a taken-up message through the chat agent with the live work state
   - repo: main
   - spec: `docs/program/specs/20261223135007_route-a-taken-up-message-through-the-cha.md`
   - summary: When a user message is taken up mid-work, control passes to the chat agent until it finishes handling it, and the background work stays suspended meanwhile. The chat agent answers questions directly from the roadmap, the current release and its stage, the current task and its stage, and the runtime control flow, and decides which operation the request needs. Unit tests cover direct answers from live state and the suspension of background work until the chat agent is done.

3. `20261223135007_respec-a-task-named-by-a-user-request-wi` Respec a task named by a user request without disturbing the queue
   - repo: main
   - spec: `docs/program/specs/20261223135007_respec-a-task-named-by-a-user-request-wi.md`
   - summary: A request that changes a task's requirements respecs that task while background work is suspended: when it names the current task, the current task continues from where it was after the respec; when it names a queued task, that task stays queued with its rewritten requirements and the coder returns to the current task. Unit tests cover both the current-task and queued-task cases.

4. `20261223135007_replan-the-current-release-for-a-request` Replan the current release for a request that changes it
   - repo: main
   - spec: `docs/program/specs/20261223135007_replan-the-current-release-for-a-request.md`
   - summary: A request that changes the current release is routed to replanning of that release alone while background work is suspended, and the release continues under the new plan once handling finishes; nothing outside the replanned release changes. Unit tests cover the routing decision and the confinement of the replan.

5. `20261223135007_record-unrelated-requests-on-the-roadmap` Record unrelated requests on the roadmap whenever a release is current
   - repo: main
   - spec: `docs/program/specs/20261223135007_record-unrelated-requests-on-the-roadmap.md`
   - summary: Routing of an unrelated owner request follows the recorded owner answer to q-c0c4bc127209: while any current release exists — running, planned, paused or between its tasks — the request is recorded on the roadmap, and only when no release is current is it handed straight to sizing and planning. Unit tests cover each current-release state and the no-release case, and the next-release selection stage keeps its own behaviour.

6. `20261223135007_prove-daemon-owned-user-message-handling` Prove daemon-owned user-message handling and routing in a real end-to-end run
   - repo: main
   - spec: `docs/program/specs/20261223135007_prove-daemon-owned-user-message-handling.md`
   - summary: Add a declared real-run end-to-end scenario over the real daemon and chat path with background work on several agents: messages are taken up only after the step in progress and the task resumes, the chat agent answers a question from live state, a respec of the current task and of a queued task behaves as specified, a current-release change replans that release, and an unrelated request is recorded on the roadmap with a current release but starts immediately when none is current. The scenario has deterministic outcomes, resets state between cases in proportion to the goal, runs through the declared end-to-end set, and fails on regression.

