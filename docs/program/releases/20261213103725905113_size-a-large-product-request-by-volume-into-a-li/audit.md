# Release audit 20261213103725905113_size-a-large-product-request-by-volume-into-a-li

- Round: 1
- Verdict: fail
- At: 2026-12-13T19:54:45+00:00

## Summary

The release delivers the roadmap/sizing/chat-action behaviour and proves it in a real interactive session (run_release_session_e2e is green on a real pseudo-terminal with the real engine). But the release is not shippable: the main repository's unit suite exits non-zero with four failures (a message answered twice, and a watched command that renews its lease but never reaches its judge), the declared client-terminal e2e command exits non-zero and crashes (the work area no longer moves with the running work, the folder-selected project's work is not shown), and the client repository's own unit suite exits non-zero, losing the earlier dialogue of a continuing session. The recorded coverage matrix is also stale: its task indices do not match the tasks that delivered the rows (the sizing work is task 7, the real-session proof is task 5). Tasks 0-7 deliver the release request; task 8 is parallel work outside the request and is kept and reviewed. Corrected coverage is returned below.

## Findings

- [critical] [code_defect] main: The main repository's unit suite exits non-zero after the release change set: four tests fail, two of them showing an owner message answered twice. — The kept-message take-up must act on each message once and the cycle must still run its judge after the lease renewal.
- [major] [requirement_gap] code: The client no longer shows the running work as it moves, and a session started in a repository attached to a project does not show that project's running task; the client-terminal e2e command exits non-zero and then crashes.
- [major] [requirement_gap] code: A continuing client session no longer carries its earlier dialogue with the next message; the client repository's unit suite exits non-zero with ten failures and one error.
- [minor] [process_defect] main: The recorded requirement coverage matrix maps every row to the wrong tasks, so its evidence cannot be checked against the delivered work. — Use the corrected coverage returned by this audit as the release's live coverage record.
