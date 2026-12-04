# Release audit 20261202180122204305_forgel-code-usable-terminal-session-and-real-ter

- Round: 1
- Verdict: fail
- At: 2026-12-04T17:08:25+00:00

## Summary

The replanned release delivers the terminal-usability repair and a real-terminal gate: task 11 makes the terminal an append-only journal with state stated once and no writes on scroll/idle/resize, task 9 removes the periodic idle refresh and makes typing echo immediate, task 7 confines in-place redrawing to the composed input line so selections survive, task 8 draws diffs/markdown/code, and task 10 adds a gating real xterm/Xvfb run on the installed client against the real engine. QA and independent review pass, the gate is green on installed forgel-code 0.5.0-alpha.4, and the internal alpha is the correct pre-publication state. The supplied coverage matrix was stale: it attributed every requirement to cancelled tasks 0-4 and cited decisions absent from the owner statement, so I remapped every row to the delivering tasks 7-11 and added installation, engine-version and publication rows. One owner-visible gap remains: the real-terminal run's reported steps do not exercise the detailed activity view of tool activity or editing text in the input line, so AC-8's 'every offered capability' is not evidenced. That is a major requirement_gap; the rest of the change set shows no blocking code, security, migration or contract defect.

## Findings

- [major] [requirement_gap] main: The real-terminal scenario's reported steps never exercise the detailed activity view of tool activity or editing text in the input line, so AC-8's claim that every offered capability was exercised is not supported. — The real-terminal run should open the detailed activity view of tool activity and edit text in the input line, judge the terminal screen with expected-versus-observed evidence, and fail when either does not respond.
