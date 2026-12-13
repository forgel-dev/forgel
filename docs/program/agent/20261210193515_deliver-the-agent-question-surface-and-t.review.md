# Task Review: Deliver the agent question surface and the unfiltered no-project mode in the client

- Task: `20261210193515_deliver-the-agent-question-surface-and-t`
- Project: `forgel-1d2bf685`
- Verdict: **PASS**
- Finished: 2026-12-13T06:29:22+00:00

## Summary

The attributed change is a coherent refinement of the client's no-project mode: it makes the session recognise a daemon report whose own text already states every project's work and shows that listing once, keeps a report that only names (or partially states) its projects readable by falling back to each project's own state/key, and preserves the daemon's own row layout so a narrow terminal cannot glue one project's state onto another project's identity. The new helpers (report_state_text, report_rows, lists_its_projects) are documented, the read path in InteractiveSession.read_daemon_state stays a thin read of the engine's `projects` command with no model access, no project adoption and no filtering removed, and the accompanying README and CHANGELOG text states behaviour rather than volatile internals. Tests are added (a listing that states every project is shown once; the listing/partial-state and narrow-screen cases in the second commit) and none are removed or weakened, and the remaining question-surface and project-mode behaviour of the task specification is present in the repository state and exercised by the real-terminal end-to-end session (single-select by pick and by typing, multi-select, several pending questions, project-set and no-project modes), which QA ran green. No secrets, debug or generated files are committed, and the attributed files are the documentation and code the change actually needs.

## Requirements

- A pending question from an agent permitted to ask is presented on screen with every predefined option it offers (FR-1).: pass — Question rendering and the idle-session question read are present in the delivered change set (tests/test_questions.py, tests/test_interactive.py), and the question step is exercised in the real-terminal session.
- A single-answer question offers a free-text entry distinct from its predefined options, and choosing an option or typing delivers exactly that decision (FR-2, FR-3, FR-4).: pass — Delivered question surface takes exactly one of the two; the end-to-end session answers a single-select question both by picking an option and by typing.
- A multi-answer question shows individually selectable options plus the free-text entry, and one submission delivers exactly the selected options together with any typed answer (FR-5, FR-6).: pass — Checkbox-style multi-select with typed answer beside it is covered by the client tests and the real-terminal multi-select step.
- Several pending questions appear together as an ordered list, each leaving once answered while the others stay pending (FR-7).: pass — The list-of-pending-questions behaviour is covered by the question tests and the real-terminal session step for several pending questions.
- The decision is delivered to the asking agent and a question surface appears only for a question the agent actually posed (FR-8).: pass — Answers are forwarded to the engine's own answer command; non-question output is not turned into a surface, and the end-to-end session checks the agent continues on the decision.
- With a project set, only that project's messages appear and everything the owner sends belongs to it (FR-9, FR-10, AC-8, AC-9).: pass — Project-set filtering and attribution are untouched by the diff and remain exercised by the folder-derived and explicitly chosen project steps of the real-terminal session.
- With no project set, every daemon message from every project appears unfiltered, in arrival order and visibly attributable to its own project (FR-11, AC-10).: pass — read_daemon_state still appends the daemon's own report and each project's own state under its own key, and the new helper only suppresses a second copy when the report's text already states every project's work; tests cover a fully stated report, a naming-only report and a project whose work moves.
- The session never inherits the engine's current project (FR-12, AC-11).: pass — No inheritance path is added or changed; the no-project mode is reached only by folder absence or an explicit clear, as the delivered project handling and its end-to-end step show.
- Changing the project state takes effect for subsequent messages (FR-13).: pass — The set/clear commands re-resolve the mode for later messages; unchanged by the diff and covered by the existing project-mode behaviour.
- All of it is observable in a real terminal session against the real engine, and that session fails on question-delivery or project-filtering regressions (FR-14, AC-12).: pass — The real-terminal gate (tests/e2e/run_client_terminal_e2e.py) drives the installed client under Xvfb + xterm with its own question and project-mode steps; QA's environment e2e passed.
- Documentation changes describe behaviour, not volatile implementation detail, and no automated check reads documentation (D-106, D-109).: pass — The README and CHANGELOG paragraphs describe user-visible behaviour of the unfiltered mode and the installer check; no documentation-reading test is added.
- No test is weakened or deleted without justification, and the change is internally consistent with every needed file (D-097, D-104, D-125).: pass — No test removals were detected; the added tests in tests/test_idle_session.py match the new helpers, and the attributed files are exactly the code, tests and docs the change needs.

## Blocking

- none

## Test Removals

- none


