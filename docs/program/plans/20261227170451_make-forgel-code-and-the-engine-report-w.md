# Plan: Make Forgel Code and the engine report work truthfully and pick up owner messages between steps: a sent message never disappears, a queued message is taken between individual steps of every agent at every stage, the screen shows a live two-line project/release/task block with real stages beneath the input plus concrete actions, code diffs and release history in the main area, and the chat agent answers any question about the current state accurately and in plain language.

- Plan: `20261227170451_make-forgel-code-and-the-engine-report-w`
- Project: `forgel-1d2bf685`
- Created: 2026-12-27T17:42:41+00:00
- Tasks: 7

## Notes

Product intent:
The owner wants Forgel Code to be a trustworthy live window into the work: what the owner types never vanishes into nothing, a message the owner sends is picked up at the very next step of whatever agent is working so the owner never waits for an agent to finish or hand over, and the screen always shows where the work really stands — the current project, the current release with its stage and task counts, the current task with its concrete stage, the actual actions being taken, the code changes being made, and the history of the release — together with a chat agent that answers about the current state truthfully, matching live reality at every stage, in words a user understands instead of internal process labels.

User experience:
The owner works in Forgel Code in a real terminal. The owner types a message and presses Enter: the message stays on screen continuously until the work output for it appears. When the owner sends a message while an agent is working, the agent finishes its current single step — one model call, one tool call or one command — and the message is handled immediately at every stage of every agent, including planning, specification, coding, quality verification, review, audit and release finalization. Directly below the input window a two-line block shows the current project, the current release and the current task; the task line carries the concrete stage the task is in and the release line carries the release's stage from planning through audit and finalization together with how many tasks are done out of the total, all updating live as the work moves. The main area shows the individual actions of the work as they happen, shows code diffs with an oversized diff shortened to one page and marked as shortened, and keeps the history of work on the release rather than only task transitions. Asking the chat agent about the work at any moment — including right after a release has been chosen and while planning is under way — returns an accurate plain-language answer about the current release and its stage, the current task and its stage, which agent is working and what it is doing, and the roadmap. This replaces the current client behaviour where the sent message disappears, the work area shows only task-to-task transitions, the block under the input does not exist, and the chat agent reports no active release during planning and answers in process jargon.

Roadmap:
- Keep a message sent in Forgel Code continuously visible from the moment it is sent until the work output for it appears, so it never disappears while the engine accepts it, queues it or starts work on it.
- Take a queued owner message between individual steps of every agent at every stage of the work — one model call, one tool call or one command — instead of waiting for an agent handover, a task end or a release stage end.
- Show the current project, the current release with its stage and task counts, and the current task with its concrete stage in a separate two-line block directly below the input window, updated in real time.
- Show the concrete actions of the work in the main area — model steps, runtime operations, code diffs shortened to one page with a truncation marker, and the history of work on the release — instead of only transitions between tasks.
- Make the chat agent answer any question about the current state of the work in full correspondence with live reality at every stage, including during planning, in plain language a user understands.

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

Release sizing (binding): the request is one release.

The request is one release covering five owner remarks; all work is in the existing repositories main (engine) and code (client), with no new repositories. Ordering: the engine must first report truthful live work state — the task's concrete stage (each role/stage it passes through), the release's stage from planning through audit and finalization with finished/total task counts, the concrete actions taken, and the history of work on the release — over the existing daemon API and its live event stream, because the client renders exactly that (the SDK passes daemon event fields through unchanged, so no SDK change is needed; assumed from the SDK's documented pass-through behaviour). Then the engine takes queued owner messages at every single step of every agent at every stage. Client tasks follow: keeping the sent message visible until output appears (independent of the engine), the two-line block below the input window, and the main area with actions, one-page diffs with a truncation marker and release history. The chat agent task then makes its answers match the live state, including while a release is chosen and being planned, in plain language without internal process jargon. The last task extends the declared real-terminal end-to-end scenario set (which lives in main's tests/e2e and exercises the installed client against a real daemon) to prove all five behaviours and fail on regression. The recorded owner question q-f651bc460810 concerned the next-release selection agent's ranking signals and is not affected by, and does not bear on, this release; no unresolved ambiguity remains in the request.

## Release review findings

task 3 [defect]: Task 3 declares 'End-to-end scope: - none: proven by unit tests only', yet it changes the Forgel Code terminal screen that the declared real-terminal command `python3 -m forgel.test_wrapper --adapter forgel-e2e -- env PYTHONPATH=src python tests/e2e/run_client_terminal_e2e.py` exercises: it draws two permanent rows below the input window on every drawing of the screen. The task's own Risks state 'The real-terminal verification delivered earlier expects nothing drawn below the input window; once the block sits there, that expectation no longer matches the screen and has to be brought in line by the release's real-terminal verification work on the engine side.' A task that changes behaviour covered by a declared end-to-end command must name that command and exactly the scenarios it affects; it cannot declare an empty list and be proven by unit tests only. Correction: name the declared real-terminal command and the existing scenarios of the screen layout/resize/identity set whose expectations the two new rows change (or the scenario that proves the block), as the task's end-to-end scope.; task 4 [defect]: Task 4 declares 'End-to-end scope: - none: proven by unit tests only', although it changes what the Forgel Code terminal main area writes while work runs, and its own requirements D2 ('Scrolling through the output and selecting text change nothing on the screen; a selection stays and can be copied'), D3 ('Typing stays responsive while entries arrive: a typed character appears within 100 milliseconds') and D4 ('Changing the window size with entries and a shortened diff on screen redraws them without leftover frame fragments') restate exactly the real-terminal behaviours the declared command `python3 -m forgel.test_wrapper --adapter forgel-e2e -- env PYTHONPATH=src python tests/e2e/run_client_terminal_e2e.py` exercises (selection/copy, typing latency, clean resize, diff rendering). A task that changes behaviour covered by a declared scenario must name that command and only the scenarios it affects. Correction: declare the real-terminal command with the scenarios of selection/copy, typing latency, resize cleanliness and diff presentation that the new live entries touch.; task 6 [completeness]: Task 3 records that the already delivered real-terminal verification 'expects nothing drawn below the input window' and that this expectation 'has to be brought in line by the release's real-terminal verification work on the engine side', but task 6 - the only task owning the declared real-terminal set in main's tests/e2e - states in its Assumptions that the previously delivered terminal requirements 'stay in force and stay covered by their existing scenarios' and constrains that 'No existing test or declared scenario may be deleted or weakened'. No task's requirements or acceptance cover bringing the existing declared scenario that asserts nothing is drawn below the input window in line with the new two-row block. As written the full declared run of the release audit fails on that scenario and no task owns the change. Correction: give task 6 an explicit requirement and acceptance to update the existing declared real-terminal scenarios whose screen expectations the block below the input window invalidates (without deleting or weakening their other checks), and reflect those affected existing scenarios in its end-to-end scope.

## Release review findings

task 6 [completeness]: The set of existing real-terminal scenarios invalidated by this release is stated differently by the tasks that change the screen and by task 6, the only task that owns the declared real-terminal set in main's tests/e2e, so part of that update belongs to no task. Task 3's end-to-end scope names 'startup_identity, screen_regions, work_state, work_movement, live_progress, live_activity, bounded_history, resize, resize_live, resize_cleanup' as the scenarios whose screen expectations the two permanent rows change; task 4's end-to-end scope names 'live_activity, live_progress, diff, select_and_copy, scrolling, typing, resize_live, resize_cleanup, bounded_history' and its scope states the existing scenarios keep every check 'with their screen expectations brought in line where the new live entries, the shortened diff and the release history change what the screen holds'. Task 6's end-to-end scope lists only 'screen_regions, work_state, work_movement, other_project, folder_project, no_inheritance, live_progress, bounded_history, resize_live, resize, resize_cleanup, typing' among the existing scenarios, and its constraint limits the single allowed expectation change to 'the screen expectation about the area below the input window ... while every other check of that scenario stays unchanged', with its assumptions stating that previously delivered requirements 'stay in force and stay covered by their existing scenarios, except that the screen expectations those scenarios hold about the area below the input window are updated'. Task 4 is confined to repository code (its constraint: 'The change concerns Forgel Code only') and cannot change the scenarios that live in main, so the expectation updates for diff presentation (a scenario task 4 itself declares, whose old fixed-row cut the task replaces with a one-page shortened diff plus marker), selection/copy over the new entries, scrolling and live activity are delivered by no task; as written the release audit's full declared run of the command fails on those scenarios with no owner of the fix. Correction: give task 6 an explicit requirement, acceptance criterion and end-to-end scope entries for bringing in line every existing scenario whose screen expectations this release invalidates — including at least startup_identity, live_activity, diff, select_and_copy and scrolling as named by tasks 3 and 4 — without removing or weakening their other checks, and widen task 6's sole-exception constraint to allow those expectation updates; or, where a named scenario's expectations are not in fact changed, remove it from task 3's and task 4's end-to-end lists so that tasks 3, 4 and 6 name exactly the same affected scenario set.

## Release review

The release review found the set sufficient. Covered requirements: 7.

## Repositories

- none

## Backlog

1. `20261227174240_report-the-concrete-task-stage-release-s` Report the concrete task stage, release stage with counts, work actions and release history on the live work stream
   - repo: main
   - spec: `docs/program/specs/20261227174240_report-the-concrete-task-stage-release-s.md`
   - summary: The engine's live work state and event stream carry what a client needs to show the truth in real time: the current project, the current release with its stage across the whole life of the release — from being chosen and planned through specification, execution, verification, audit and finalization — together with the number of finished and total tasks, the current task with its concrete stage naming every role and stage it passes through (planning, requirements, coding, quality verification, review, rework and so on, not only pending/running/done), each concrete action as it is taken (model steps, tool or command calls, runtime operations), and the history of work on the release rather than only transitions between tasks. Needed because the client can only display truthful live state that the engine actually reports.

2. `20261227174240_take-a-queued-owner-message-at-every-sin` Take a queued owner message at every single step of every agent at every stage
   - repo: main
   - spec: `docs/program/specs/20261227174240_take-a-queued-owner-message-at-every-sin.md`
   - summary: An owner message sent while work is running is picked up at the next completed single step of whatever agent is working — one model call, one tool call or one command — regardless of the agent and the stage, including planning, requirements writing, coding, quality verification, review, release audit and release finalization, not only at handovers between agents, task ends or stage ends. The handling agent takes control, handles the message, and the interrupted work resumes from the exact step it reached without losing work. Needed because the owner must never wait for an agent to finish or hand over.

3. `20261227174240_keep-a-sent-message-visible-until-the-wo` Keep a sent message visible until the work output for it appears
   - repo: code
   - spec: `docs/program/specs/20261227174240_keep-a-sent-message-visible-until-the-wo.md`
   - summary: In Forgel Code the owner's message stays on screen continuously from the moment it is sent until the work output for it appears — through sending, queueing, engine acceptance and the start of work on it — instead of disappearing into nothing for any interval. Needed because the message must never look lost while the engine takes it up.

4. `20261227174240_show-a-two-line-live-project-release-and` Show a two-line live project, release and task block below the input window
   - repo: code
   - spec: `docs/program/specs/20261227174240_show-a-two-line-live-project-release-and.md`
   - summary: A dedicated two-line block directly below the input window shows the current project, the current release (its stage across planning through audit and finalization, plus how many tasks are finished out of the total) and the current task with its concrete stage, updating in real time as work on the task and release moves; when no project is selected the block says so instead of mixing in work of other projects. Needed because the owner must see at a glance where the work actually stands at every moment.

5. `20261227174240_show-concrete-work-actions-one-page-diff` Show concrete work actions, one-page diffs with a truncation marker and release history in the main area
   - repo: code
   - spec: `docs/program/specs/20261227174240_show-concrete-work-actions-one-page-diff.md`
   - summary: The main area of Forgel Code shows the concrete work as it happens — each model step, tool or command call and runtime operation — rather than only transitions from one task to another; code changes are shown as diffs, with an oversized diff shortened to at most one page and clearly marked as shortened; and the history of work on the release is shown alongside the task list, so the owner can follow the release from planning onward. Needed because the owner must see what the agents and the runtime are actually doing and what is changing in the code.

6. `20261227174240_answer-any-question-about-the-current-wo` Answer any question about the current work state accurately and in plain language
   - repo: main
   - spec: `docs/program/specs/20261227174240_answer-any-question-about-the-current-wo.md`
   - summary: The chat agent answers any question about the current state of the work from the live state at that moment: the current release and its stage even when the release has just been chosen and planning is under way, the current task and its concrete stage, which agent is working and what it is doing at every stage, and the roadmap; and it answers in words an ordinary user understands instead of internal process labels and role jargon. Needed because today the chat agent reports no active release during planning and answers in terminology the owner cannot follow.

7. `20261227174240_prove-live-work-visibility-step-level-pi` Prove live work visibility, step-level pickup and status answers in a real-terminal end-to-end run
   - repo: main
   - spec: `docs/program/specs/20261227174240_prove-live-work-visibility-step-level-pi.md`
   - summary: The declared real-terminal end-to-end scenario set exercises the installed Forgel Code client against a real daemon and proves all five behaviours end to end: a sent message stays visible until its output appears, a message sent while an agent works is picked up at the next single step outside coding stages as well, the two-line block below the input window updates live through task and release stages with counts, the main area shows concrete actions, a diff shortened to one page with its truncation marker and the release work history, and the chat agent's answers about the state during planning and during work match reality without internal jargon. Scenarios have deterministic, reliably verifiable outcomes, fully reset state between them, and fail loudly on any regression of these behaviours. Needed so the delivered work is proven in the real terminal and cannot silently regress.

