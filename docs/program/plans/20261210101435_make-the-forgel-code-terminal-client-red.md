# Plan: Make the Forgel Code terminal client redraw cleanly after a window resize, paste multi-line text without sending it, let agents that need a decision ask the owner structured single- and multi-select questions rendered like Claude Code, keep exactly two project modes (an explicitly set project or none, with engine inheritance removed), and reach the engine's commands through a slash suggestion list that leaves hand-typing and ordinary arrow and Enter behaviour intact — all proven by real-terminal end-to-end verification that fails on regression.

- Plan: `20261210101435_make-the-forgel-code-terminal-client-red`
- Project: `forgel-1d2bf685`
- Created: 2026-12-10T10:36:30+00:00
- Tasks: 8

## Notes

Product intent:
Forgel Code must become a dependable interactive terminal environment in the class of Claude Code: a client that redraws cleanly at any terminal size, never sends a message by accident, lets the agent ask structured questions the owner answers with a pick or their own words, keeps exactly one honest notion of the active project, and exposes the engine's command surface through a discoverable slash entry with suggestions, without losing the screen, colour, live-progress and real-terminal guarantees already delivered.

User experience:
The owner opens Forgel Code in a real terminal and resizes the window: the screen redraws cleanly with no broken frame characters or garbage at the bottom. They paste a multi-line text: it lands in the input window and waits there, and only Enter sends it. When an agent needs a decision the client shows the question with a short list of ready-made options plus a way to type their own answer; several pending questions appear as a list, and a multi-select question appears with checkboxes and a free-text form. Starting inside a folder of a repository attached to a project makes that project active, and it can also be set by command: only that project's messages are shown and everything sent belongs to it; when no project is set the client shows every daemon message unfiltered and nothing is inherited from the engine. Typing a slash opens a suggestion list filtered as they keep typing; arrows move through it, Enter accepts an entry, and hand-typing plus arrow and Enter elsewhere behave as before.

Roadmap:
- The engine lets an agent that is granted the capability pose structured questions — options plus a free-form answer, several questions as a list, and a multi-select variant — and returns the owner's answer to the asking agent.
- The engine's message stream carries an explicit project scope so a client can request one project's messages or all messages.
- The client renders single- and multi-select questions with free-text answers and returns the owner's answer to the engine.
- The client applies exactly two project modes — explicitly set project (by command or from the folder) with everything attributed to it, or no project with every daemon message shown — and drops inheritance from the engine.
- The client offers slash-command suggestions with arrow and Enter handling while hand-typing keeps working.
- The client inserts a pasted multi-line text into the input without sending it.
- The client redraws cleanly after a terminal resize with no stray frame characters.
- The real-terminal end-to-end verification covers all of the above and fails on any regression.

The goal spans the two existing repositories, so the repository list stays empty and every task names its repository. The engine tasks come first because the client cannot render agent questions or honour a project scope until the engine exposes them: the structured question mechanism and the project-scoped message stream, both in main. The client tasks follow in dependency order in code: question rendering (needs the engine question contract), the two project modes (needs the scoped stream), then the three client-only behaviours that depend on no engine work — slash suggestions, multi-line paste and clean resize redraw. The real-terminal end-to-end verification lives in main's tests/e2e folder and must exercise all five behaviours at once, so it is last; it is the gate that fails the release on regression. Owner decision D-052 replaces D-038: there is no project inheritance from the engine — an unset project shows every daemon message unfiltered. D-050 keeps the free-text entry point out of the slash list. Each task is one cohesive behaviour in one repository, so none bundles independent features.

## Release review

The release review found the set sufficient. Covered requirements: 9.

## Repositories

- none

## Backlog

1. `20261210103630_add-a-structured-agent-question-mechanis` Add a structured agent question mechanism to the engine
   - repo: main
   - spec: `docs/program/specs/20261210103630_add-a-structured-agent-question-mechanis.md`
   - summary: Give the engine a universal way for an agent to put a decision question to the owner: ready-made options plus a way for the owner to answer in their own words, several pending questions delivered as a list, and a separate multi-select variant where more than one option may be chosen. The capability is granted only to the agents that need it, and the owner's answer is returned to the asking agent so it can continue with that decision instead of guessing.

2. `20261210103630_carry-an-explicit-project-scope-on-the-e` Carry an explicit project scope on the engine message stream
   - repo: main
   - spec: `docs/program/specs/20261210103630_carry-an-explicit-project-scope-on-the-e.md`
   - summary: The engine's message stream identifies which project each message belongs to and lets a reader request either one project's messages or all messages, without attributing anything through the engine's own current project. This is the contract the client needs in order to implement exactly two project modes honestly.

3. `20261210103630_render-agent-questions-and-return-the-ow` Render agent questions and return the owner's answer in the client
   - repo: code
   - spec: `docs/program/specs/20261210103630_render-agent-questions-and-return-the-ow.md`
   - summary: Forgel Code shows a pending agent question in the terminal the way Claude Code does: the list of options together with a free-text form, several pending questions presented as a list, and the multi-select variant with a checkbox interface and its own free-text form. The owner's choice or typed answer is sent back to the engine as the answer to that question, with keyboard navigation that does not disturb normal input behaviour.

4. `20261210103630_apply-exactly-two-project-modes-in-the-c` Apply exactly two project modes in the client
   - repo: code
   - spec: `docs/program/specs/20261210103630_apply-exactly-two-project-modes-in-the-c.md`
   - summary: Forgel Code keeps only two modes: an explicitly set project, chosen by command or derived from the working folder, where only that project's daemon messages are shown and everything sent is attributed to it; or no project, where every daemon message is shown unfiltered. Inheritance of the project from the engine is removed, so nothing is ever attributed to a project the owner did not set.

5. `20261210103630_offer-slash-command-suggestions-in-the-c` Offer slash-command suggestions in the client
   - repo: code
   - spec: `docs/program/specs/20261210103630_offer-slash-command-suggestions-in-the-c.md`
   - summary: Typing a slash opens a suggestion list of the engine's own commands, filtered as the owner keeps typing; arrows move through the list and Enter accepts the highlighted entry, while continuing to type narrows it. Hand-typing a command and ordinary arrow and Enter behaviour everywhere else keep working exactly as before, and the free-text entry point is not part of the list.

6. `20261210103630_insert-pasted-multi-line-text-without-se` Insert pasted multi-line text without sending it
   - repo: code
   - spec: `docs/program/specs/20261210103630_insert-pasted-multi-line-text-without-se.md`
   - summary: Pasting text that contains a line break places the whole text in the input window and leaves it there for editing; the message is sent only when the owner presses Enter themselves, so no reply is ever sent by accident from a paste.

7. `20261210103630_redraw-the-client-screen-cleanly-after-a` Redraw the client screen cleanly after a terminal resize
   - repo: code
   - spec: `docs/program/specs/20261210103630_redraw-the-client-screen-cleanly-after-a.md`
   - summary: After the terminal window is resized the client redraws to the new size with no stray frame characters or garbage left at the bottom of the screen, keeping the existing regions, colours, border and working-state section intact.

8. `20261210103630_prove-all-new-client-behaviours-in-a-rea` Prove all new client behaviours in a real terminal session
   - repo: main
   - spec: `docs/program/specs/20261210103630_prove-all-new-client-behaviours-in-a-rea.md`
   - summary: Extend the real-terminal end-to-end verification so a freshly installed client is driven in a real terminal session through cleaning up after a resize, pasting multi-line text that must not send, answering single- and multi-select agent questions with a pick and with typed text, both project modes with and without filtering, and slash suggestions driven by arrows and Enter alongside hand-typing. The verification fails the release when any of these behaviours regresses.

