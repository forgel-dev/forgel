# Plan: Size a large product request by volume into a living roadmap of releases, plan only the first release, and keep the chat agent able to answer about and act on the running work in real time

- Plan: `20261213103833_size-a-large-product-request-by-volume-i`
- Project: `forgel-1d2bf685`
- Created: 2026-12-13T10:57:36+00:00
- Tasks: 8

## Notes

Product intent:
The owner wants Forgel to stop treating every request as one release. A request that genuinely needs several large iterations must be cut into a sequence of releases held on a roadmap, with only the first planned now, and that roadmap must stay a working tool the owner edits and the chat agent reads. In parallel, the chat agent must become an operative channel over the running work: the owner asks where the work stands and gets a true answer about the roadmap, the release, the task and the control flow, and any change the owner asks for is identified and performed or handed to the agent that owns it, on the next iteration of the main loop.

User experience:
The owner writes a large request as usual. Before any plan exists, Forgel states the sizing it took: either the request is one release and planning starts, or it is several releases, the first of which is planned and the rest appear as named later releases with their functionality. While the release runs, the owner types at any time: where are we, and gets the current stage of the release and of the running task; drop that task, change what a task must do, replan the release with this added feature, stop this release, move that item to the next release, and each is carried out or handed to the owning agent, with the answer stating which. Nothing the owner says waits for the running iteration to end, and nothing the owner says cuts the running iteration short.

Roadmap:
- Estimate the volume of a new product request with research at hand, and decide between one release and a split into several releases
- Record the later releases of a split request, with the functionality each covers, on a roadmap that only the first release is planned from
- Make the planner and the auditor account for the bounded volume of one release and for the roadmap instead of the owner's full request
- Let the owner add, remove, change and move roadmap items, and give the chat agent access to the roadmap
- Give the chat agent live access to the roadmap, the current release and its stage, the current task and its stage, and the order in which control passes between agents
- Handle an owner message during a running release on the next iteration of the main loop without interrupting the iteration in progress
- Give the chat agent the actions the owner may ask for while work runs: cancel a task, change a task's requirements, replan the release, stop the release, and update the roadmap
- Prove the whole behaviour in a real interactive session against the real engine

The behaviour is already fully specified by the owner's binding decisions D-053…D-065, so no external research is needed; the reference to Claude Code only concerns the already delivered client rendering. D-119 places the roadmap inside the product description, so the roadmap is recorded and edited there rather than in a new subsystem. All eight tasks live in the engine repository: the delivered Forgel Code client already forwards free text and renders daemon messages and agent questions, and the requirement is that the chat agent inside the engine sizes, records, answers and acts — no client behaviour changes, so no task is placed in `code`. Ordering: sizing first because nothing can be split before the volume decision exists, then roadmap recording (only the first release is planned), then planner/auditor awareness, then the live state the chat agent answers from, then non-interrupting delivery of an owner message, then the two action groups (roadmap editing, running-work actions), and last the real interactive-session proof, which can only be meaningful once every behaviour exists. Assumptions recorded: a roadmap edit affects only releases that are not already running, while changing work already underway is done through replan/stop; the release audit keeps judging the planned release against the roadmap rather than the owner's full request.

## Release review

The release review found the set sufficient. Covered requirements: 13.

## Repositories

- none

## Backlog

1. `20261213105736_size-a-new-product-request-by-volume-bef` Size a new product request by volume before planning
   - repo: main
   - spec: `docs/program/specs/20261213105736_size-a-new-product-request-by-volume-bef.md`
   - summary: The product agent estimates the volume of a new owner request, using the repository-reading and web research tools when the estimate needs them, and states the resulting decision to the owner: the request is compact and goes to planning as one release, or it is genuinely several large iterations and is split. This must exist first because every later behaviour depends on a sizing decision existing before a plan does.

2. `20261213105736_record-the-later-releases-of-a-split-req` Record the later releases of a split request on a living roadmap
   - repo: main
   - spec: `docs/program/specs/20261213105736_record-the-later-releases-of-a-split-req.md`
   - summary: When the sizing decision is a split, the later releases are written to the roadmap with the functionality each covers, and only the first release is handed to planning; the owner can see which releases were recorded and what each one contains. Without this a split request would either lose its later parts or be planned as a whole.

3. `20261213105736_make-the-planner-and-the-release-auditor` Make the planner and the release auditor work from the bounded release and the roadmap
   - repo: main
   - spec: `docs/program/specs/20261213105736_make-the-planner-and-the-release-auditor.md`
   - summary: The planner and the release auditor receive the roadmap and the one release being planned, and judge the work against that bounded scope instead of the owner's full request. Otherwise the split has no effect and the planner and auditor keep planning and auditing the whole request at once.

4. `20261213105736_give-the-chat-agent-live-state-about-the` Give the chat agent live state about the running work
   - repo: main
   - spec: `docs/program/specs/20261213105736_give-the-chat-agent-live-state-about-the.md`
   - summary: The chat agent answers from the roadmap, the current release and its stage, the current task and its stage, and the order in which control passes between agents, so an owner question about where the work stands gets a true answer instead of a guess.

5. `20261213105736_handle-an-owner-message-during-a-running` Handle an owner message during a running release without interrupting the iteration
   - repo: main
   - spec: `docs/program/specs/20261213105736_handle-an-owner-message-during-a-running.md`
   - summary: A message the owner sends while work runs is taken up on the next iteration of the main loop while the iteration in progress finishes undisturbed, so asking a question or requesting a change never cuts running work short and never waits for a release to end.

6. `20261213105736_let-the-chat-agent-add-remove-change-and` Let the chat agent add, remove, change and move roadmap items
   - repo: main
   - spec: `docs/program/specs/20261213105736_let-the-chat-agent-add-remove-change-and.md`
   - summary: The owner can change what later releases contain without touching a running release: the chat agent adds, removes, changes and moves roadmap items on request, and the roadmap it later reads and plans from reflects that change.

7. `20261213105736_let-the-chat-agent-cancel-a-task-change-` Let the chat agent cancel a task, change its requirements, replan the release and stop the release
   - repo: main
   - spec: `docs/program/specs/20261213105736_let-the-chat-agent-cancel-a-task-change-.md`
   - summary: While work runs, the chat agent determines which of these the owner's request needs — cancel a task, change a task's requirements, replan the release with new requirements, stop the release — and performs it or hands it to the agent that owns it, telling the owner which it did.

8. `20261213105736_prove-the-whole-behaviour-in-a-real-inte` Prove the whole behaviour in a real interactive session
   - repo: main
   - spec: `docs/program/specs/20261213105736_prove-the-whole-behaviour-in-a-real-inte.md`
   - summary: A real interactive session against the real engine shows the sizing statement on a large request, the roadmap it records, truthful answers about the release and task, each action carried out through the session, and a message answered without interrupting running work; the check fails on regression, so the behaviour cannot silently dissolve as it has before.

