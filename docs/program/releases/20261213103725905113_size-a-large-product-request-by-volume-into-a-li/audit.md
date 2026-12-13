# Release audit 20261213103725905113_size-a-large-product-request-by-volume-into-a-li

- Round: 2
- Verdict: fail
- At: 2026-12-13T23:34:22+00:00

## Summary

The engine-side roadmap/sizing/chat work is delivered and both unit suites are green (main: 1567 tests OK; code: 1044 tests OK), and the self-hosting, client, session and control e2e runs passed. The audit fails on the program e2e set the runtime ran: `tests/e2e/run_release_session_e2e.py` exits 1 (the mid-cycle owner message step reports that the running iteration did not record its own result) and `tests/e2e/run_client_terminal_e2e.py` exits 1 with three failures in the Forgel Code terminal (plain Enter no longer sends ordinary text, an unchanged state is repeated, the live-work area is not kept to its place and size). Both break behaviour this release owns, so the release is held: the mid-cycle message behaviour is sent back to its own task, and the client work area / keyboard handling to the task that changed the redraw and input paths. The round-1 coverage claim that the release-session check is green on a real terminal is stale and is corrected below; the round-1 claim that the whole suite is red is also stale, both unit suites now pass.

## Findings

- [major] [code_defect] main: The release-session e2e fails: when the owner writes during a running iteration, the iteration is not recorded with a result of its own before the kept message is taken up. — The running iteration must keep and record the outcome it reached on its own, so the owner sees the result of the iteration that was running when the message arrived.
- [major] [code_defect] code: The client terminal e2e fails: plain Enter no longer sends ordinary input, an unchanged state is repeated, and the live-work area is not kept to its place and compact size. — Enter must keep sending ordinary input when no list is open, an unchanged state must not be re-printed, and the live-work area must update in place without growing or moving.
