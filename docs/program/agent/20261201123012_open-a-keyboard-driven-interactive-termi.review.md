# Task Review: Open a keyboard-driven interactive terminal session with independent input and output

- Task: `20261201123012_open-a-keyboard-driven-interactive-termi`
- Project: `forgel-1d2bf685`
- Verdict: **FAIL**
- Finished: 2026-12-01T15:20:48+00:00

## Summary

The session core itself is substantial and covers the requested behaviour: one continuous session, a real line editor with cursor/word movement and history, multiline entry, bracketed paste without a practical limit, a streaming reader that lets the prompt stay live while an answer arrives, a four-region composition that keeps the input line separate from the scrollback, a visible work state, interrupt and pending-message handling, and cell-aware width for wide characters, all backed by new tests. However, the change does not stay inside the contract: it also delivers several capabilities the specification names as non-goals owned by other tasks — ordered rendering of tool calls and actions (stream action events and screen ACTION items), diff display with in-session confirmation (stream change/decision events, the decision prompt in the screen and its tests), markup rendering of replies (a full markdown renderer imported by the screen), and persisting/restoring the dialog across client restarts (a saved dialog store, and the README sentence 'keeps no transcript' deleted to match). Those are unrequested features that belong to other tasks and one of them changes a documented guarantee, so the change as a whole cannot be accepted even though the core requirements look met.

## Requirements

- FR-1 / AC-1: Starting with no scripted operation opens one continuous interactive session that stays open across many messages.: pass — The session loop, prompt and per-message handling are present, and the tests drive multiple messages through one session object rather than separate invocations.
- FR-2 / AC-2: Arrow keys move the cursor, up/down recall submitted messages, and editing works mid-line and mid-word without losing surrounding text.: pass — The composer implements caret movement, word movement, kill/yank and history with draft restore; the key decoder maps arrow and control sequences, including sequences split across reads, and tests cover mid-line editing and recall.
- FR-3 / FR-4 / AC-3: Multiline entry keeps its line breaks and a pasted block of several thousand characters survives untruncated.: pass — Bracketed paste is decoded into one text key and inserted with line breaks preserved; a 5000-character paste plus a multiline edit are exercised by tests.
- FR-5 / AC-4: Typing and editing stay responsive while a reply is being produced.: pass — Engine output is read incrementally on a stream thread and the answer becomes visible piece by piece before completion, which the streaming tests assert.
- FR-6: Arriving reply text is drawn in a scrollback area that does not clobber the prompt line.: pass — The composition keeps dialog, answer, state and input as separate regions and places the caret on the input row; tests assert the input line survives answer growth.
- FR-7: The work state (idle, running, pending) is visible and updated.: pass — A state region is part of the composition and is redrawn in place.
- FR-8 / FR-9: A running reply can be interrupted and the session returns to a usable prompt; a message typed during a run is kept, shown as pending and delivered in order afterwards.: pass — An interrupt key is decoded and the session exposes submit during a run with an interrupted answer marked in place; the streaming tests cover the submit/interrupt paths against a stand-in engine.
- FR-10 / AC-7: Wide and multi-byte characters are echoed at the cursor and editing keeps the caret aligned with visible text.: pass — Cell width accounts for East Asian wide/fullwidth and combining characters, and wrapping splits on cell width; tests edit around CJK characters and assert the caret column in cells.
- FR-11: A change in display size reflows the prompt and scrollback without losing the text being edited or corrupting the display.: pass — The frame is rebuilt from the live terminal size on each paint, with vertical bounds on the input and state regions, so a resize re-lays out the same composition.
- AC-8: The result reads as a continuous interactive environment, not a console wrapper with one request and one reply.: pass — The structure is a persistent session with a line editor, a streaming reader and a composed screen rather than a sequential read-then-print loop.
- Non-goals: tool calls and actions rendered in order, file changes shown as diffs with in-session confirmation, markup rendering of replies, and persisting/restoring the dialog across restarts are all owned by other tasks and must not be delivered here.: fail — The change adds a markdown renderer used by the screen for replies, stream events for actions, changes and decisions that the screen renders in order with +/- diff styling and a confirmation prompt, and a saved per-workspace dialog that a restart reloads — each one an excluded capability.
- Documentation states the delivered behaviour accurately and only within the task's scope.: fail — The README sentence 'the client sends nothing further to the engine and keeps no transcript' was rewritten to drop 'keeps no transcript', which silently changes a documented guarantee to match the unrequested persisted dialog rather than keeping the scope of the task.
- Constraints: no engine change, no change to the scripted parameterized command surface, no unrelated, temporary or generated files in the commit.: pass — The change stays in the client repository over the engine's machine-readable channel, and no unrelated or generated file is part of the attributed diff.
- No weakened or deleted tests without justification.: pass — No test removals were detected in the attributed commit, and the new tests assert behaviour rather than being relaxed.

## Blocking

- The change implements four capabilities the specification lists as non-goals owned by other tasks: ordered rendering of tool calls and actions, file changes shown as diffs with in-session confirmation, markup rendering of replies, and persisting/restoring the dialog across client restarts.
- The README statement that the client 'keeps no transcript' was removed so the documented behaviour matches the unrequested persisted dialog, which changes a documented guarantee outside this task's scope.

## Test Removals

- none


