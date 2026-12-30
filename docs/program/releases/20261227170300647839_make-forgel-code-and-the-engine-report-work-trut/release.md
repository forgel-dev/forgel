# Release 20261227170300647839_make-forgel-code-and-the-engine-report-work-trut

- Project: `forgel-1d2bf685`
- Request: Make Forgel Code and the engine report work truthfully and pick up owner messages between steps: a sent message never disappears, a queued message is taken between individual steps of every agent at every stage, the screen shows a live two-line project/release/task block with real stages beneath the input plus concrete actions, code diffs and release history in the main area, and the chat agent answers any question about the current state accurately and in plain language.
- Class: minor
- Status: tagged
- Finalized: 2026-12-30T18:06:17+00:00

## Repositories

| Repository | Preset | Base | Version | Tag | Commit | GitHub release | Detail |
|---|---|---|---|---|---|---|---|
| `main` | python | 0.23.0 | 0.24.0 | v0.24.0 | 8717dcd4f0fe9d19e8e19ae2ac5959d9af2d0d5b | — | no API token for a GitHub release: no usable GitHub credentials; GitHub auth request failed: <urlopen error _ssl.c:1063: The handshake operation timed out>; no PAT; no GitHub CLI session |
| `code` | python | 0.15.0 | 0.16.0 | v0.16.0 | cd81653b25780547448b269e4626ae3b7f060fbc | https://github.com/forgel-dev/code/releases/tag/v0.16.0 | — |
| `sdk` | python | 0.1.0 | 0.2.0 | v0.2.0 | 630cda4b1eba0dfd49182a29aa480b086fe7e209 | https://github.com/forgel-dev/sdk/releases/tag/v0.2.0 | — |

## Release audit

- Verdict: pass
- Summary: Audited release 20261227170300647839 against the full owner request (five points of the 2026-12-27 message, D-156..D-162) and the release's own supporting requirements. No bounded scope and no roadmap/planned releases exist, so the whole recorded request is the scope. All recorded owner questions (8) carry an owner answer and none is unanswered or declined; the release's product decisions D-156..D-162 are direct restatements of the owner's message, and no decision conflicts with another or with the conversation.

Verification in this audit: every recorded command exits 0 — output:unit:1 (main) 2772 tests OK, output:unit:2 (code) 1374 tests OK, output:unit:3 (sdk) 146 tests OK, all with 0 skipped; output:e2e:1..8 all exit 0. The client terminal e2e (output:e2e:6) passes 59 of 59 scenarios on the real stack (installed client 0.16.0-alpha.10 from the code repository, real engine 0.24.0-alpha.9, real terminal devices, real daemon), including work_block_live (two lines directly below the input window with project, release stage, finished/total counts and the task's concrete stage, moving by itself through planning to finalization), oversized_diff (at most one page with a truncation marker and the rest reachable), release_history_actions (individual actions and release history in the main area), status_answers (the chat agent's answer agrees with the engine's live state, names release/task/stage/working agent/roadmap, is the answer shown on the terminal, and carries no internal labels), the seven pickup_* scenarios (planning, requirements writing, coding, quality verification, review, release audit, release finalization) and the message-visibility/typing scenarios. Scenario progress (59/59), state reset (67.85 s against a 241.40 s limit) and cleanup checks pass. The round-4 coverage rows that were NOT MET (status_answers proof and the code unit failure) are resolved by this audit's runs, so the release record's matrix is stale and is replaced below.

Change set: the delta on main (work_state.py planning-release resolution, terminal e2e status-answer checks, tests), on code (interactive session settle/late-report handling, bounded waiting rows, client-named request id, shell-only source check in install.sh, strengthened and new tests) and on sdk (refusal check for recorded addresses not local to the machine) is attributable to release tasks 0-10 and introduces no regression, secret leak, data migration or destructive operation. Versions are internal alphas (main 0.24.0-alpha.9, code 0.16.0-alpha.10); no final version is present. One minor advisory is recorded; it does not block.
- Findings:
- [minor] [process_defect] code: The client repository's remote-daemon tests were moved from a hostname-addressed remote target to a literal loopback address throughout, and neither the task record nor the repository states why. — Record the reason for the address change in the task record so the coverage of a hostname-addressed remote target is explicit.
- Gate decision: agree
- Gate reason: All recorded checks exit 0 (unit:1 2772, unit:2 1374, unit:3 146, e2e:1..8 all green, 0 skipped), every release task is done with QA pass and review pass, the real-terminal scenarios covering each acceptance criterion (message_visibility, the seven pickup_* stages, work_block_live, oversized_diff, release_history_actions, status_answers, typing) are verified as passed, the only finding is a minor non-blocking advisory, so the pass verdict is consistent with the evidence.
- Gate retained findings:
  - [1] The client repository's remote-daemon tests were moved from a hostname-addressed remote target to a literal loopback address throughout, and neither the task record nor the repository states why. — The recorded diff shows the existing remote-daemon tests switched from localhost hostnames to 127.0.0.1 with no accompanying comment or record entry, exactly as the finding states; it is correctly rated minor and non-blocking because the hostname path remains covered by the SDK's own checks and the client's tests still exercise remote sessions end to end.
- Gate rejected findings:
- none
- Gate errors named on a re-ask:
- none

## Final versioning

- Versions finalized: True
- Internal alpha versions replaced by the final version:
- `code:forgel_code/__init__.py`: 0.16.0-alpha.10 -> 0.16.0
- `main:pyproject.toml`: 0.24.0-alpha.9 -> 0.24.0
