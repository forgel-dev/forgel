# Plan: Forgel Code: interactive agent environment with Claude Code-level functionality — a terminal client over the Forgel engine that behaves like Claude Code rather than a console wrapper around line-based request/response.

- Plan: `20261201001510_forgel-code-interactive-agent-environmen`
- Project: `forgel-1d2bf685`
- Created: 2026-12-01T00:39:35+00:00
- Tasks: 8

## Notes

Existing repositories main (engine) and code (client) are already in the project graph, so none are listed here; tasks reference their ids directly. The blocked release was stuck on a contradiction the audit raised — the recorded request said the engine stays as published while asking for behaviour the published engine cannot provide. The owner resolved it in the conversation ("Да можешь менять движок в этом релизе если это требуется"), so the engine work comes first and the client work rides on top of the live session stream it produces. Order inside the engine: incremental reply, then action reporting, then in-session confirmation of proposed changes — each is one cohesive change a developer can test alone. Order inside the client: the full-screen session with real keyboard handling is the foundation, because rendering incremental output, markdown, actions and diffs each need a screen and an input area to draw into; rendering tasks then follow in the order the owner listed them. The five cancelled client tasks from the previous attempt are carried into client tasks 4-8 rather than restarted from scratch. Both repositories are interacting, so the declared e2e gates for each stay the contract and the client keeps its existing environment harness. Nothing here deploys, publishes, tags or installs from an unpublished artifact, and no task is documentation-only. The escalated uncommitted files from earlier audit tasks (an older installer rework and localization notes) belong to unrelated change sets and are outside this milestone.

## Release review findings

task -1 [contradiction]: The recorded request still carries the pre-resolution statement that the engine does not change, while tasks 0-2 change the engine in repository main. Overview: "The engine stays as published; only the client is rebuilt." and Product Intent: "The engine Forgel and the client stay one installed pair; only the client is rebuilt." These directly contradict task 0 ("The engine begins delivering reply text to the caller before the reply is complete"), task 1 ("The engine reports every action the agent performs...") and task 2 ("Confirm proposed file changes inside a session", repository main), and also contradict task 1's own constraint "The engine may change in this release where the interactive behaviour requires it, as the owner decided." The same document goes further and states "No explicit user decisions were recorded in this conversation" in its User Decisions section, although the binding decisions artifact records D-001 to D-007 and the plan notes quote the owner's decision that the engine may be changed in this release. The requirement of record therefore both omits the recorded decisions and re-asserts the engine-stays-published position the owner resolved, so the release set is internally inconsistent at the top and will be rejected again on the same point until the recorded request carries the resolution.

## Release review

The release review found defects in the set:
- task -1 [contradiction]: The recorded request still carries the pre-resolution statement that the engine does not change, while tasks 0-2 change the engine in repository main. Overview: "The engine stays as published; only the client is rebuilt." and Product Intent: "The engine Forgel and the client stay one installed pair; only the client is rebuilt." These directly contradict task 0 ("The engine begins delivering reply text to the caller before the reply is complete"), task 1 ("The engine reports every action the agent performs...") and task 2 ("Confirm proposed file changes inside a session", repository main), and also contradict task 1's own constraint "The engine may change in this release where the interactive behaviour requires it, as the owner decided." The same document goes further and states "No explicit user decisions were recorded in this conversation" in its User Decisions section, although the binding decisions artifact records D-001 to D-007 and the plan notes quote the owner's decision that the engine may be changed in this release. The requirement of record therefore both omits the recorded decisions and re-asserts the engine-stays-published position the owner resolved, so the release set is internally inconsistent at the top and will be rejected again on the same point until the recorded request carries the resolution.

## Repositories

- none

## Backlog

1. `20261201003935_stream-a-session-reply-as-live-events` Stream a session reply as live events
   - repo: main
   - spec: `docs/program/specs/20261201003935_stream-a-session-reply-as-live-events.md`
   - summary: A session reply reaches the calling program incrementally while it is still being produced, as a sequence of events that ends in a completion, instead of arriving only as one finished block. Without this the client has nothing to display before the whole answer exists, which is exactly the one-shot request/response behaviour the owner rejected.

   - blocked: the respec correction is invalid: task index -1 is outside the plan
2. `20261201003935_report-agent-actions-and-their-results-a` Report agent actions and their results as session events
   - repo: main
   - spec: `docs/program/specs/20261201003935_report-agent-actions-and-their-results-a.md`
   - summary: The engine surfaces what the agent is doing while it works — which action runs, in what order, and how it ended — as part of that same live session stream, so a client can display the work instead of only the final text.

   - blocked: the respec correction is invalid: task index -1 is outside the plan
3. `20261201003935_confirm-proposed-file-changes-inside-a-s` Confirm proposed file changes inside a session
   - repo: main
   - spec: `docs/program/specs/20261201003935_confirm-proposed-file-changes-inside-a-s.md`
   - summary: When a session proposes changes to files, the engine presents them as a reviewable proposal and accepts an approval or rejection from the same session, applying the change only after that decision. This gives the client a real confirmation step to offer rather than an unreviewable side effect.

   - blocked: the respec correction is invalid: task index -1 is outside the plan
4. `20261201003935_replace-the-linear-input-loop-with-a-ful` Replace the linear input loop with a full-screen session
   - repo: code
   - spec: `docs/program/specs/20261201003935_replace-the-linear-input-loop-with-a-ful.md`
   - summary: The client stops being a single linear stream of prompt and print: it takes over the screen and keeps separate areas for the running reply, the conversation and the input line. Input gains genuine keyboard handling — arrow keys, cursor movement and editing within the line, input history, multi-line entry and long pasted text with no length cut-off. This is the foundation the remaining client tasks draw into.

   - blocked: the respec correction is invalid: task index -1 is outside the plan
5. `20261201003935_show-the-reply-as-it-arrives-while-the-o` Show the reply as it arrives while the owner keeps typing
   - repo: code
   - spec: `docs/program/specs/20261201003935_show-the-reply-as-it-arrives-while-the-o.md`
   - summary: The client renders the answer incrementally as events arrive, keeps the surrounding state visible, and leaves the input usable during the run so the owner can keep composing, interrupt or follow up without waiting for the reply to finish.

   - blocked: the respec correction is invalid: task index -1 is outside the plan
6. `20261201003935_render-answers-as-formatted-markdown-wit` Render answers as formatted markdown with highlighted code
   - repo: code
   - spec: `docs/program/specs/20261201003935_render-answers-as-formatted-markdown-wit.md`
   - summary: Assistant answers read as formatted text in the terminal — headings, lists, tables, inline markup and syntax-highlighted code blocks — instead of raw markup characters, matching the expected look of a coding-agent terminal.

   - blocked: the respec correction is invalid: task index -1 is outside the plan
7. `20261201003935_show-the-agent-s-actions-and-tool-calls-` Show the agent's actions and tool calls in the session
   - repo: code
   - spec: `docs/program/specs/20261201003935_show-the-agent-s-actions-and-tool-calls-.md`
   - summary: Each action the agent performs appears as a visible transcript entry with its order and outcome, so the owner follows what the agent did rather than inferring it from the final answer alone.

   - blocked: the respec correction is invalid: task index -1 is outside the plan
8. `20261201003935_show-proposed-changes-as-diffs-and-confi` Show proposed changes as diffs and confirm them in the session
   - repo: code
   - spec: `docs/program/specs/20261201003935_show-proposed-changes-as-diffs-and-confi.md`
   - summary: Proposed file changes appear as readable diffs with their additions and removals, the owner approves or rejects them inside the session, and the interface reflects the outcome. This closes the last piece of the requested Claude Code-level parity for this milestone.

   - blocked: the respec correction is invalid: task index -1 is outside the plan
