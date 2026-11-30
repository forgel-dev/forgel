# Plan: Forgel Code: interactive agent environment with Claude Code-level functionality — a terminal client over the Forgel engine that behaves like Claude Code rather than a console wrapper around line-based request/response.

- Plan: `20261130194202_forgel-code-interactive-agent-environmen`
- Project: `forgel-1d2bf685`
- Created: 2026-11-30T19:58:13+00:00
- Tasks: 6

## Notes

Product intent:
Forgel Code must be a terminal application at the level of Claude Code, covering the 20% of its behaviour that the owner named, while remaining a client of the Forgel engine. The engine stays installed as a working pair with the client; the client is what is rebuilt, and the engine is not re-released unless it is genuinely required.

User experience:
The owner starts Forgel Code in a repository and works in one live, non-serial interface: a multi-line keyboard input with history that never truncates a long message, a running dialogue where the agent's activity unfolds while the answer is produced, visible tool calls and agent actions, diffs shown inline and confirmed inside the interface, rendered markdown and code, and a session context with history that persists. Acceptance is judged by this experience: if after the rebuild the dialogue is again single-threaded, the input is one line, and tool calls, diffs and markdown are not shown, the result is not accepted.

Roadmap:
- Live terminal interface: a single non-serial conversation surface that keeps updating while the agent works, replacing the line-based request/response loop.
- Full keyboard input: multi-line composition with history and no limit on message length.
- Agent activity: tool calls and actions shown as they happen, with their results readable in the conversation.
- Diffs: changes presented and confirmed inside the interface instead of being applied invisibly.
- Rich output: markdown and code rendered with highlighting.
- Session context and history: the conversation keeps its context and the owner can return to earlier exchanges.
- Installation and documentation kept consistent with the engine-and-client pair already released.

Both repositories already exist in the project graph (main = engine, code = client, code depends on main), so no repository is created or re-added. The previous release of this milestone (code 0.4.0) was cancelled as a whole, so its commits are in the tree but unreleased and unverified: the plan therefore re-decomposes the goal into cohesive work packages rather than assuming the surfaces are finished. Ordering rationale: the client can only show a live dialogue, tool calls and inline diffs if the engine emits them while it works, so the two engine changes come first; the engine must keep ending a request with the same single closing answer for callers that ask for no progress, which is the one real tension the requirements writer has to resolve (a caller that asks to follow the work sees progress, every other caller keeps today's answer). Client work follows: first the live surface (growing answer, tool calls with results, inline diffs and an in-interface decision), then the session's own context and history, since history can only be shaped once the live items exist. The end-to-end gate lives in main because the environment mounts the client there and the project e2e commands already drive both repositories; it must run the real client in a real terminal (pty, standard library only) against a scripted model, because the acceptance is the experience and a captured stream cannot prove a live screen. Documentation is last, in code, and is text verified by review only. Assumptions: 'Claude Code-level' is the owner's named 20% — multi-line input with history, one non-serial live surface, visible tool calls and actions, inline diffs confirmed in-interface, rendered markdown and code, and persisted session context — and not a copy of Claude Code's remote services or permissions model; the engine stays a separate installed process and gains no new client-side responsibility. Scoped-out risks noted for later: very long messages travel as process arguments, so the requirements writer should keep the no-truncation promise at the level of what the owner types and sees, not of an argument size.

## Blocked task

Show progress, tool calls and diffs live in the session: The block is not a missing capability: the specification declares a comparison example (an agent environment the owner named as a behavioural benchmark) as a blocking external dependency, while the task's own text says it is "not a runtime dependency" and every requirement and acceptance criterion is observable in the client's own session surface against the engine's progress reports. No owner decision or new access can satisfy a dependency that the work does not need, so the defect is in the specification and must be rewritten there, not retried.

## Release review

Skipped: the plan has blocked tasks that need a decision.

## Repositories

- none

## Backlog

1. `20261130195813_report-the-agent-s-work-while-it-answers` Report the agent's work while it answers
   - repo: main
   - spec: `docs/program/specs/20261130195813_report-the-agent-s-work-while-it-answers.md`
   - summary: One free-form request currently produces nothing until the whole answer exists, so no client can show activity while the agent works. The engine must report, to a caller that asks to follow the work, the answer text as it grows and each repository inspection or other agent action together with its outcome, and still end the request with exactly the one closing answer that callers which ask for nothing extra read today. This is the engine half of the live dialogue and the precondition for every visible tool call and action the owner must see.

2. `20261130195813_confirm-a-file-change-inside-the-request` Confirm a file change inside the request
   - repo: main
   - spec: `docs/program/specs/20261130195813_confirm-a-file-change-inside-the-request.md`
   - summary: A change the agent wants to apply is either applied or not at all, with no way for the owner to see it first. The engine must be able to withhold such a change, present it in a form the owner can read as a difference, wait for the owner's decision on the same running request, apply it only when accepted, leave the files untouched when refused, and continue the request afterwards with the outcome recorded. Without this, diffs cannot be presented and confirmed inside the interface.

3. `20261130195813_show-progress-tool-calls-and-diffs-live-` Show progress, tool calls and diffs live in the session
   - repo: code
   - spec: `docs/program/specs/20261130195813_show-progress-tool-calls-and-diffs-live-.md`
   - summary: The session must turn the engine's reports into one non-serial surface: the owner's message stays on screen, the answer grows in place while it is produced, each action the agent performs is shown with its target and readable result, a withheld change is shown as a difference, and the owner confirms or refuses it from the input without leaving the session. Long messages and long answers are never cut, nothing is shown twice, and a surface that is not a terminal still reads in order.

   - blocked: The block is not a missing capability: the specification declares a comparison example (an agent environment the owner named as a behavioural benchmark) as a blocking external dependency, while the task's own text says it is "not a runtime dependency" and every requirement and acceptance criterion is observable in the client's own session surface against the engine's progress reports. No owner decision or new access can satisfy a dependency that the work does not need, so the defect is in the specification and must be rewritten there, not retried.
4. `20261130195813_keep-the-conversation-s-context-and-hist` Keep the conversation's context and history
   - repo: code
   - spec: `docs/program/specs/20261130195813_keep-the-conversation-s-context-and-hist.md`
   - summary: The session must persist the dialogue of the project the owner works in, reopen it on the next start with earlier exchanges readable, let the owner move back through them and return to the newest, recall earlier messages into the input, and send the next request as a continuation of that same conversation. A restart must not feel like a fresh conversation, and switching projects must not mix one project's dialogue into another's.

5. `20261130195813_gate-the-experience-end-to-end-in-a-real` Gate the experience end to end in a real terminal
   - repo: main
   - spec: `docs/program/specs/20261130195813_gate-the-experience-end-to-end-in-a-real.md`
   - summary: Acceptance is the experience, and today the cross-repository gate only drives one-shot machine-readable commands in captured output. A scenario must start the real engine with a scripted model and the real client in a real terminal, then prove from that terminal what the owner sees: a multi-line message of unbounded length submitted as one request, an answer that becomes visible before it ends, a tool call with its result, a change shown as a difference and confirmed inside the interface, rendered markdown and code, an interrupted answer that keeps its shown part, and a restarted session that shows the earlier dialogue and continues it.

6. `20261130195813_document-the-live-session` Document the live session
   - repo: code
   - spec: `docs/program/specs/20261130195813_document-the-live-session.md`
   - summary: The client's user documentation and changelog must describe the session the owner actually gets: multi-line composition with history and no limit on message length, one continuously updating dialogue, activity and tool calls visible as they happen, changes shown and confirmed before they are applied, rendered markdown and code, and a dialogue that survives a restart. The interactive section must no longer state that leaving keeps no transcript, and the install, update and uninstall commands stay consistent with the released pair.

