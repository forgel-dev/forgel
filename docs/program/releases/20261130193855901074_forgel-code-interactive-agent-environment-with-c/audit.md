# Release audit 20261130193855901074_forgel-code-interactive-agent-environment-with-c

- Round: 8
- Verdict: fail
- At: 2026-12-02T10:40:18+00:00

## Summary

The change set builds substantial client and engine session machinery (streaming, keyboard composer, markdown, action trail, in-session diff decisions, transcript continuity, engine failure tolerance) and the repository suites pass, but the release is not verifiable as the owner-defined product experience: the only recorded observation of the installed client states that the session was never held, while the coverage matrix claims it was observed live. In addition the owner's installation/engine-version requirement has no coverage row, the still-accepted minimum engine version is older than the engine capabilities the new client relies on, and an engine console change is present in the range with no owning task.

## Findings

- [critical] [requirement_gap] code: The release has no working demonstration of the interactive session it claims: its own recorded observation says the session could not be made and claims no behaviour, yet the coverage matrix reports it as observed live in a real terminal. — Show the delivered client's session in one short bounded observation against an engine that actually answers — streaming answer while input stays usable, ordered actions, a diff decided inside the session, rendered markup, and a restart continuing the same conversation — and report honestly if any behaviour is absent instead of passing on the claim.
- [major] [requirement_gap] code: The owner requirement that the client remain installable as a stable copy with intact installation and engine-version integration has no row in the coverage matrix, and the only installation evidence reports a copy identifying as the previous release version. — Demonstrate that installing the delivered client produces a stable copy runnable from any directory that reports the version being released and starts against the engine version this release pairs with, and give that requirement its own coverage row with a delivering task and evidence.
- [major] [requirement_gap] code: The client still accepts engine 0.1.0 as its minimum, but the in-session diff proposal/decision and action-start events it now depends on are delivered only by this release's engine work at 0.2.0, so an accepted engine silently loses the review step. — Confirm the session's required behaviours against the engine version this release actually pairs with, and refuse an engine that cannot provide them with the actionable message the owner expects instead of letting changes bypass the in-session decision.
- [major] [process_defect] main: The engine's console module changed by 18 lines in the release range without any task specifying, attributing or reviewing that console behaviour. — Have the owning task state and review the console behaviour that changed, or cover that change with its own reviewed task before it ships.
