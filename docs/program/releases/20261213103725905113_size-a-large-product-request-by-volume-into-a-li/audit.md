# Release audit 20261213103725905113_size-a-large-product-request-by-volume-into-a-li

- Round: 6
- Verdict: fail
- At: 2026-12-14T13:28:15+00:00

## Summary

The roadmap/real-time release itself is largely delivered and its own gate is green: unit suites exit 0 (main 1592 tests OK, code 1049 tests OK) and the declared e2e gates for self-hosting, client, session, control and the new run_release_session_e2e.py all pass, showing sizing before a plan, the roadmap with only the first release planned, bounded planning/audit scope, a message taken at the next iteration, truthful status/control answers, and cancel/respec/replan/stop/roadmap actions. The blocking problem is the other repository: the installed client's real interactive terminal gate (tests/e2e/run_client_terminal_e2e.py) exits 1 with dozens of failures after this release's client changes — input content lost after a resize and after a paste, no slash suggestion list, typing not echoed whole, the work area changing from one row to two as work moves, region colours not observed, selections over the screen no longer stable, another project's task shown in a project-scoped session, and the driver crashing with QuestionNotFound. In addition the same gate still asserts the superseded rule that a session with no project names no task at all, which contradicts D-047/D-052 and must be replaced by a check of the delivered unfiltered mode. The release therefore ships with a required real-terminal verification red and unverified, so shipping would regress previously delivered terminal behaviour.

## Findings

- [critical] [code_defect] code: The client changes of task 10 leave the installed client's real interactive terminal session broken: the declared terminal gate exits 1 with dozens of failures across input, paste, slash suggestions, typing, selection, region colours, the live work area and project-scoped work. — Restore the client's real terminal session to the behaviour the previous release delivered and keep the new work area in place while it moves.
- [major] [requirement_gap] main: The declared real-terminal verification of the client is red because it still requires the superseded no-project rule (naming no task at all), so the unfiltered no-project mode decided in D-047/D-052 has no passing real-terminal verification. — Bring the real-terminal check in line with the accepted project modes and prove the unfiltered mode there.
