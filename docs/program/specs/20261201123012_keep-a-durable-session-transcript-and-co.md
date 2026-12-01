# Task Spec: Keep a durable session transcript and continue the dialogue in the same context

## Document Information

| Field | Value |
|-------|-------|
| Feature | Keep a durable session transcript and continue the dialogue in the same context |
| Project | — |
| Task | `20261201123012_keep-a-durable-session-transcript-and-co` |
| Plan | `20261201121303_forgel-code-interactive-agent-environmen` |
| Repository | `code` |
| Status | Specification |
| Version | 1.0.0 |
| Created | 2026-12-01T12:30:12+00:00 |
| Source | Plan `20261201121303_forgel-code-interactive-agent-environmen` |
| Author | Forgel requirements writer |

## Research

—

## Overview

The interactive Forgel Code client keeps the conversation only while it runs, so ending it discards the dialogue and the next start opens an empty session with no earlier context; a reply the owner cuts short leaves no trace either. Without a durable conversation the client stays a sequence of one-off requests instead of one continuous agent session.

**Outcome:** A conversation held in the client survives the client ending, the terminal closing and the machine restarting: starting the client again in the same working place shows the earlier dialogue in order, keeps an interrupted reply visibly marked as interrupted, and continues the same conversation so the next answer is given with the earlier turns at hand.

## Product Intent

Forgel Code must be a real interactive agent environment over the Forgel engine at the Claude Code 20/80 level, not a console wrapper around ask-answer requests. A terminal agent session is defined by a conversation that persists and can be resumed, so dialog history and context belong to the core slice, while the client stays a thin UI and the engine stays the execution harness.

## User Experience

The owner works in one session and closes the terminal whenever convenient. On the next start the earlier dialogue is there in the same place, the owner scrolls back through it and simply types the next message; the agent answers as a continuation of that conversation rather than as a stranger receiving a first question. A reply the owner cut short is still visible in the history, plainly marked as interrupted, and the conversation goes on after it.

## Roadmap

—

## Goals

- Make the interactive dialogue durable so that closing the client never ends the conversation.
- Restore the most recent conversation on start in the same working place, complete and in order.
- Continue the same conversation after a restart by making the earlier turns available to the agent again.
- Keep an owner-interrupted reply in the history, clearly marked, and let the conversation go on after it.
- Preserve the marked-up appearance of replies and the distinction between speakers in restored history.
- Keep the client thin and everything else it already does unchanged.

## Non-Goals

- A pixel-identical reproduction of another product's screen; the requirement is behavioural comparability
- Browsing, listing, naming, searching, exporting, editing or pruning past conversations beyond the single most recent one
- A conversation picker or an explicit start-fresh workflow as a user-facing feature of this task
- Sharing a conversation between several users, devices or machines, or any remote or hosted session storage
- Moving model access, sandbox execution, independent QA, review or release control into the client
- Removing or changing the non-interactive way of using the engine that scripts rely on
- Full feature parity with another agent product beyond the agreed 20/80 slice
- The cancelled machine-readable-failures work and any requirement not present in the owner's feature document

## User Decisions

| ID | Decision | Source |
|----|----------|--------|
| — | Forgel Code must be a full interactive agent environment like Claude Code; the console utility with a single input-output stream is explicitly rejected. | Recorded decision D-008 (owner message in the decision log) |
| — | The original 20/80 requirement means a real slice of that functionality, not the roughly one percent delivered by earlier console iterations. | Recorded decision D-009 (owner message in the decision log) |
| — | The agent dialog must show tool calls and actions, diffs, marked-up replies and context/history, and must not be a single-threaded input-output loop. | Recorded decision D-011 (owner message in the decision log) |
| — | Forgel Code is a thin UI client over the Forgel engine; the parameterized engine command surface stays and the chat mode is what the client replaces. | Recorded decisions D-002 and D-012 (owner messages in the decision log) |
| — | The client lives in a separate public repository in the same organization as the engine, is installed as Forgel Code and imports nothing from the engine. | Recorded decisions D-004, D-013 and D-014 (owner messages in the decision log) |
| — | The Forgel engine may be changed in this release where that is required to deliver the Claude Code-level environment. | Recorded decision D-017 (owner message in the decision log) |
| — | The previously invented machine-readable-failures work is cancelled and the owner's feature document is the source of truth. | Recorded decision D-015 (owner messages in the decision log) |
| — | The blocked Forgel Code release is replanned into ordered, independently verifiable tasks rather than one oversized task. | Recorded decision D-016 (owner messages in the decision log) |

## Functional Requirements

- **FR-1**: Durable conversation: the client keeps the dialogue of an interactive session durably, so that ending the client, closing the terminal or restarting the machine does not destroy any completed exchange of that conversation.
- **FR-2**: Automatic restore: when the client starts again in the same working place, it restores the conversation held there instead of opening an empty dialogue, without a separate action by the owner to get the history back.
- **FR-3**: Complete restored history: every owner message and every agent reply of the restored conversation appears exactly once, in the order in which it occurred, with nothing dropped, duplicated or reordered.
- **FR-4**: Robust keeping: an abrupt end of the client still leaves the conversation readable, so the next start restores every exchange completed before it.
- **FR-5**: Keeping does not disturb the dialogue: keeping the conversation never removes, duplicates or reorders an exchange, and never blocks the owner from entering the next message or the session from showing the next reply.
- **FR-6**: Context continuity: when the owner sends a new message in a restored conversation, the agent receives the earlier dialogue of that conversation, in order, together with the new message, so its answer can rely on what was said before the restart.
- **FR-7**: Conversation scoping: only the turns of the restored conversation in the current working place take part; turns from other conversations or other working places never appear in the restored session or in what the agent receives.
- **FR-8**: Owner text is faithful: the owner's message text is kept and restored unaltered, including non-Latin characters, line breaks and long messages, so the text the agent receives after a restart is the text the owner originally submitted.
- **FR-9**: Interrupted replies are kept: a reply the owner interrupts stays in the conversation, is shown in the session and is marked as interrupted, visibly distinguishable both from a completed reply and from a failed one.
- **FR-10**: Interruption survives a restart: after the client starts again, an interrupted reply is still shown as interrupted in its place in the history, and the exchanges before it are unaffected.
- **FR-11**: Continuation after interruption: a message sent after an interrupted reply continues the same conversation, and the interrupted reply remains part of what the agent receives.
- **FR-12**: Rendering fidelity after restore: a restored reply is displayed with the same marked-up appearance it had while live — headings, lists, emphasis, code spans, fenced code blocks, tables and quotes — never as raw markup characters where the live session showed formatted text.
- **FR-13**: Speaker distinction: restored owner messages and restored agent replies remain visually distinguishable from one another in the same way as during the live session.
- **FR-14**: Final reply restored: a reply produced incrementally is restored as the finished reply the owner saw at the end, not as a jumble of partial fragments and not truncated.
- **FR-15**: Full-length scrollback: the whole restored history can be scrolled back through, beyond what fits on the visible screen, and the session stays usable with long conversations and with large pasted messages.
- **FR-16**: Preserved behaviour and thin client: everything the client already does outside this behaviour keeps working — the way scripts drive it, installation as a stable copy and the check that the engine is present when the client starts — and the client still calls no model directly, reads no project files and runs no checks of its own; model access, the sandbox, independent QA, review and release approval stay in the engine.

## User Stories

- As the owner, I want my conversation with the agent to survive closing the terminal, so that I can continue where I stopped instead of starting over.
- As the owner, I want the earlier dialogue back in front of me in the same order and appearance, so that I can trust what I am continuing from.
- As the owner, I want the agent's next answer to account for what was said before the restart, so that the session behaves as one continuous conversation.
- As the owner, I want a reply I cut short to stay in the history marked as interrupted, so that I can see what happened and go on from there.
- As the owner, I want to scroll back through the whole restored history, so that older parts of a long session remain reachable.

## Acceptance Criteria

- **AC-1**: After a conversation of at least three exchanges, ending the client and starting it again in the same working place shows all those exchanges in their original order, each exactly once, with no retyping by the owner; starting in a working place that already has a conversation restores it rather than an empty dialogue. Observed in a real terminal session.
- **AC-2**: After an abrupt end of the client in the middle of a conversation, the next start restores every exchange completed before it and the restored history is readable; continuing to use that restored conversation loses no earlier exchange. Observed in a real terminal session.
- **AC-3**: After a restart, a follow-up whose answer depends only on something said before the restart is answered consistently with that earlier turn, which shows the earlier dialogue reached the agent with the new message; a restored owner message is identical to what was originally submitted, including non-Latin characters, line breaks and long text. Observed in a real terminal session.
- **AC-4**: Turns from a different working place never appear in a restored conversation or in what the agent receives, and a new message in a restored conversation continues that conversation rather than starting a fresh one. Observed in a real terminal session.
- **AC-5**: An interrupted reply appears in the session and, after a restart, in the restored history, marked as interrupted and distinguishable from a completed reply; a message sent after it continues the same conversation with the interrupted reply still part of what the agent receives; and no earlier exchange is lost. Observed in a real terminal session.
- **AC-6**: A reply containing a heading, list, emphasis, code span, fenced code block, table and quote is displayed after a restart with the same marked-up appearance as when it was live, not as raw markup characters, with owner messages and agent replies still distinguishable from one another; a long reply that appeared incrementally is restored complete and matches what was on screen when it ended. Observed in a real terminal session and judged by review.
- **AC-7**: The restored history can be scrolled back through its full length past the visible screen, and a conversation with many exchanges and large pasted messages restores and continues without becoming unusable. Observed in a real terminal session.
- **AC-8**: The way scripts drive the client, installation as a stable copy and the check that the engine is present when the client starts behave as before, and the client still calls no model directly and runs no checks of its own while model access, the sandbox, QA, review and release approval stay in the engine. Judged by review.

## Work Packages

### 1. Durable conversation and complete restore
- Durable conversation: the client keeps the dialogue of an interactive session durably, so that ending the client, closing the terminal or restarting the machine does not destroy any completed exchange of that conversation.
- Automatic restore: when the client starts again in the same working place, it restores the conversation held there instead of opening an empty dialogue, without a separate action by the owner to get the history back.
- Complete restored history: every owner message and every agent reply of the restored conversation appears exactly once, in the order in which it occurred, with nothing dropped, duplicated or reordered.
- Robust keeping: an abrupt end of the client still leaves the conversation readable, so the next start restores every exchange completed before it.
- Keeping does not disturb the dialogue: keeping the conversation never removes, duplicates or reorders an exchange, and never blocks the owner from entering the next message or the session from showing the next reply.
- After a conversation of at least three exchanges, ending the client and starting it again in the same working place shows all those exchanges in their original order, each exactly once, with no retyping by the owner; starting in a working place that already has a conversation restores it rather than an empty dialogue. Observed in a real terminal session.
- After an abrupt end of the client in the middle of a conversation, the next start restores every exchange completed before it and the restored history is readable; continuing to use that restored conversation loses no earlier exchange. Observed in a real terminal session.

### 2. Continuity of context across restarts
- Context continuity: when the owner sends a new message in a restored conversation, the agent receives the earlier dialogue of that conversation, in order, together with the new message, so its answer can rely on what was said before the restart.
- Conversation scoping: only the turns of the restored conversation in the current working place take part; turns from other conversations or other working places never appear in the restored session or in what the agent receives.
- Owner text is faithful: the owner's message text is kept and restored unaltered, including non-Latin characters, line breaks and long messages, so the text the agent receives after a restart is the text the owner originally submitted.
- After a restart, a follow-up whose answer depends only on something said before the restart is answered consistently with that earlier turn, which shows the earlier dialogue reached the agent with the new message; a restored owner message is identical to what was originally submitted, including non-Latin characters, line breaks and long text. Observed in a real terminal session.
- Turns from a different working place never appear in a restored conversation or in what the agent receives, and a new message in a restored conversation continues that conversation rather than starting a fresh one. Observed in a real terminal session.

### 3. Interrupted replies kept and continued
- Interrupted replies are kept: a reply the owner interrupts stays in the conversation, is shown in the session and is marked as interrupted, visibly distinguishable both from a completed reply and from a failed one.
- Interruption survives a restart: after the client starts again, an interrupted reply is still shown as interrupted in its place in the history, and the exchanges before it are unaffected.
- Continuation after interruption: a message sent after an interrupted reply continues the same conversation, and the interrupted reply remains part of what the agent receives.
- An interrupted reply appears in the session and, after a restart, in the restored history, marked as interrupted and distinguishable from a completed reply; a message sent after it continues the same conversation with the interrupted reply still part of what the agent receives; and no earlier exchange is lost. Observed in a real terminal session.

### 4. Restored appearance, scrollback and preserved behaviour
- Rendering fidelity after restore: a restored reply is displayed with the same marked-up appearance it had while live — headings, lists, emphasis, code spans, fenced code blocks, tables and quotes — never as raw markup characters where the live session showed formatted text.
- Speaker distinction: restored owner messages and restored agent replies remain visually distinguishable from one another in the same way as during the live session.
- Final reply restored: a reply produced incrementally is restored as the finished reply the owner saw at the end, not as a jumble of partial fragments and not truncated.
- Full-length scrollback: the whole restored history can be scrolled back through, beyond what fits on the visible screen, and the session stays usable with long conversations and with large pasted messages.
- Preserved behaviour and thin client: everything the client already does outside this behaviour keeps working — the way scripts drive it, installation as a stable copy and the check that the engine is present when the client starts — and the client still calls no model directly, reads no project files and runs no checks of its own; model access, the sandbox, independent QA, review and release approval stay in the engine.
- A reply containing a heading, list, emphasis, code span, fenced code block, table and quote is displayed after a restart with the same marked-up appearance as when it was live, not as raw markup characters, with owner messages and agent replies still distinguishable from one another; a long reply that appeared incrementally is restored complete and matches what was on screen when it ended. Observed in a real terminal session and judged by review.
- The restored history can be scrolled back through its full length past the visible screen, and a conversation with many exchanges and large pasted messages restores and continues without becoming unusable. Observed in a real terminal session.
- The way scripts drive the client, installation as a stable copy and the check that the engine is present when the client starts behave as before, and the client still calls no model directly and runs no checks of its own while model access, the sandbox, QA, review and release approval stay in the engine. Judged by review.

## Scope Boundaries

- Keeping the dialogue of an interactive session durably for the owner
- Restoring the most recent conversation when the client starts again in the same working place
- Restoring the history in its original order, with the same visual distinction between owner messages and agent replies as during the live session
- Restoring marked-up replies as marked-up text rather than raw markup characters
- Keeping a reply interrupted by the owner in the conversation and marking it as interrupted
- Making the restored dialogue available to the agent for the next message so the conversation continues instead of restarting
- Scrolling back through the whole restored history, not only the part that fits on screen
- Surviving an abrupt end of the client without losing exchanges that were already completed
- Preserving everything the client already does outside this behaviour
- A pixel-identical reproduction of another product's screen; the requirement is behavioural comparability
- Browsing, listing, naming, searching, exporting, editing or pruning past conversations beyond the single most recent one
- A conversation picker or an explicit start-fresh workflow as a user-facing feature of this task
- Sharing a conversation between several users, devices or machines, or any remote or hosted session storage
- Moving model access, sandbox execution, independent QA, review or release control into the client
- Removing or changing the non-interactive way of using the engine that scripts rely on
- Full feature parity with another agent product beyond the agreed 20/80 slice
- The cancelled machine-readable-failures work and any requirement not present in the owner's feature document

## Risks

- Repeating the previous failure: delivering a minimal history facility and calling it an interactive environment. The acceptance explicitly rejects a result where the dialogue cannot be restored and continued.
- A kept conversation holds text beyond the moment of the session for the first time, so content the live session handled carefully can end up retained; the existing expectations about sensitive content must not be silently weakened.
- Very long conversations, very long replies and many exchanges can make restoring, rendering and scrolling slow enough that the session becomes unpleasant, which would fail the usability part of the acceptance.
- Terminal emulators differ in width handling, wrapping and scrollback, so restored history that looks right in one emulator can look broken in another.
- If the continued conversation grows without bound, the engine may refuse it or cut it short, which would break the promise that the conversation continues in the same context; keeping the continued conversation within what the engine accepts is left to the work and to the engine side.
- Restoring automatically the most recent conversation can surprise an owner who expected a fresh dialogue; this deviation is accepted deliberately and recorded above.
- Terminal behaviour is hard to automate, and earlier rounds failed when acceptance depended on an unbounded inspection; the acceptance keeps evidence bounded, and appearance is judged by review.
- The engine and the client are installed as a pair with a declared engine minimum; a conversation kept by one client version may have to be read by a later one, and no compatibility promise across client versions is recorded here.

## Open Questions

- None.

## Assumptions

- The conversation is kept by the client itself, on the owner's machine, per working place; the engine is not asked to become the store of the interactive dialogue.
- Restoring is automatic for the most recent conversation in a working place; choosing among several past conversations is not needed for this behaviour and is out of scope. An earlier conversation stays available until something replaces it; no cleanup policy is decided here.
- A reply interrupted by the owner is kept in the history and continues to take part in what the agent receives, because the owner cut it short rather than disowning what was already said.
- Restored history reuses the same rendering of replies as the live session, so markup that was formatted live is formatted after a restart.
- The engine as it exists can accept a continued conversation from the client. If it turns out that a new engine capability is required for the continuation, that becomes a separate engine change and is recorded here as a risk rather than as part of this task's acceptance.
- The existing expectations about which content the client may keep in the clear are not relaxed by this task; a kept conversation is subject to the same expectations as the live session.
- 'Large' input and 'long' conversations are judged by pasting many thousands of characters and scrolling back through many exchanges without the session becoming unusable, not by a numeric limit stated in requirements.

## Related Documents

- README.md
- CHANGELOG.md
- releases/0.3.0/plan.md

## Revision History

- 1.0.0 — initial specification for a durable session conversation with continuation in the same context.
- 1.1.0 — acceptance regrouped into cohesive working packages of at most four criteria, and implementation detail removed from every behavioural field.
- 1.2.0 — working packages made explicit with integer requirement and acceptance indices; no package exceeds four acceptance criteria.
- 1.3.0 — every working package carries a title alongside its integer indices.
