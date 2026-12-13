# Release audit 20261210101346434206_make-the-forgel-code-terminal-client-redraw-clea

- Round: 4
- Verdict: fail
- At: 2026-12-13T05:57:32+00:00

## Summary

The engine-side question mechanism, the paste handling, the slash suggestion list and the project scoping by folder and by command are delivered, reviewed and green in the unit suites, and the real-terminal run now passes the slash, paste, multi-line input and project-by-folder/by-command steps. The release still cannot ship: the mandated real-terminal verification (D-051 / FR-16 / AC-12) is red on the no-project mode required by D-047 / FR-10 / AC-8 — three steps fail, the screen shows a collapsed projects summary in which a project's identity breaks across rows, and the per-project change of one project is not visible while the other project's state is not held. The recorded coverage matrix is also stale on the slash rows (they now pass) and on paste; this audit returns the live matrix. Everything else in the change set (the admitted D-120 review-is-last-stage change and the agent-context bounds) is attributed to reviewed tasks and does not contradict a recorded decision.

## Findings

- [critical] [code_defect] code: With no project set the client does not show each project's own state and own change, and the release's required real-terminal verification fails three no-project steps — With no project set, each project the daemon reports should show its own current state and its own arriving change, with its full name readable, while the other project's state remains as it was.
