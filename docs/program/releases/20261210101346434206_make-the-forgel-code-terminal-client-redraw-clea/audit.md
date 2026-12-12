# Release audit 20261210101346434206_make-the-forgel-code-terminal-client-redraw-clea

- Round: 1
- Verdict: fail
- At: 2026-12-12T20:38:09+00:00

## Summary

The client-side feature set the owner asked for is delivered and is green in the real terminal: the client terminal e2e run I audited (tests/e2e/run_client_terminal_e2e.py, exit 0) proves clean resize at many sizes, a multi-line paste that never sends and is sent once by the owner's Enter, single- and multi-select agent questions with free text and an ordered list, both project modes with no engine inheritance, slash suggestions with arrows and Enter while hand-typing still works, and the installed client's identity (forgel-code 0.8.0-alpha.8, engine 0.6.0-alpha.8). The release cannot pass: two declared program e2e commands are red (self-hosting and control, both crashing on an environment contract that now rejects the `test` field the fixtures still write), and the client repository's unit suite exits 1 on the installer's bounded-stop check. The change set also carries engine product changes that no release task covers (the acceptance stage removed per D-120, the unit-test command dropped from the environment contract per D-125, and an unrecorded removal of every prompt, observation and file-size bound). The stale coverage row that claimed the no-project real-terminal steps were failing is corrected below: those steps now pass.

## Findings

- [critical] [code_defect] main: The self-hosting and control program e2e commands are red because their fixture environment still declares the `test` field the environment contract now rejects. — The two failing checks are the project's own user paths; make the self-hosting plan and the control repository run green again.
- [critical] [code_defect] code: The client repository's unit suite exits 1: the installer's bounded-stop check fails with a missing pid file. — The installation must stop a running client within its declared bound even when the client ignores the graceful stop, and the client's unit suite must pass on repeated runs.
- [major] [process_defect] main: The removal of the acceptance stage (recorded decision D-120) ships in this release with no release task delivering or reviewing it. — The behaviour is coherent and matches D-120; it needs an owning reviewed task so its contract (review is final, escalated files decided separately) is proven rather than only documented.
- [major] [process_defect] main: Every bound on agent prompts, conversation turns, observations, command output and written file size was removed in this release with no recorded decision and no owning task. — The change works and no test is broken; it still needs an owning task so the delivered unbounded behaviour is reviewed against the product's context model.
- [minor] [process_defect] main: The environment contract change recorded as D-125 (unit tests leave the contract; each repository has its own gate) ships with no release task, which is also why its fixtures went stale. — The contract change is consistent with D-125; attribute it to a reviewed task so the contract and every consumer of it are proven together.
- [minor] [process_defect] main: Further engine process behaviour (handover pause retention D-121, no self-lifted pause D-122, no task ordering D-123, liveness stop D-124, publication retry D-126, daemon lock survival D-127) changed in this release with no release task. — The behaviours match decisions recorded in FORGEL.md; give them one owning reviewed task rather than leaving them outside the release's task list.
