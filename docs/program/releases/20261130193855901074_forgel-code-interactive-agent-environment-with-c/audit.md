# Release audit 20261130193855901074_forgel-code-interactive-agent-environment-with-c

- Round: 6
- Verdict: fail
- At: 2026-12-02T05:56:00+00:00

## Summary

The engine half of the release is delivered and evidenced: `forgel live` streams an answer in ordered events, reports actions at start and finish, proposes file changes and applies them only on a decision, keeps sessions across restart, and the release train now refuses to publish without an audit verdict or to reuse a published version. The client half, which is what the owner's statement demands, is not demonstrated: the only recorded end-to-end session drives the engine's machine interface, while the release's own behaviour document explicitly exempts the client's screen, keyboard, rendering, diffs and installer from proof, and the coverage matrix nevertheless marks those client requirements as passing on 'live real-terminal checks' that do not exist in the evidence. The coverage matrix also omits the owner's installability/engine-version requirement, and block-quote rendering is claimed in the matrix without acceptance or evidence. The release therefore cannot be published as satisfying the owner's Claude Code-level terminal environment.

## Findings

- [major] [requirement_gap] code: The delivered terminal client's interactive behaviour is never observed end to end; the release substitutes engine-side evidence for the owner's client acceptance. — Record one bounded real-terminal observation of the installed client covering streaming, concurrent input, interruption, ordered actions, an accepted and a rejected diff, marked-up replies and a restarted continuation, and bind it to the client tasks' acceptance.
- [minor] [requirement_gap] code: The owner's requirement that the client remain installable as a stable copy with a working minimum-engine-version check is absent from the requirement coverage matrix. — Add a coverage row for the installable-copy and declared-minimum-engine behaviour, naming the delivering and verifying task and its bounded evidence.
- [minor] [requirement_gap] code: Quote (blockquote) rendering required by FR-5 is claimed in the coverage matrix but has no acceptance criterion or recorded evidence. — State and verify quote rendering as part of the marked-up reply behaviour, or record explicitly that it is deferred within the agreed 20/80 slice.
