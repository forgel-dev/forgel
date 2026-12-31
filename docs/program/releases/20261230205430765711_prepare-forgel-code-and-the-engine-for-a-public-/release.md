# Release 20261230205430765711_prepare-forgel-code-and-the-engine-for-a-public-

- Project: `forgel-1d2bf685`
- Request: Remove task acceptance everywhere in the engine and client
- Class: minor
- Status: released
- Finalized: 2026-12-31T11:38:28+00:00

## Repositories

| Repository | Preset | Base | Version | Tag | Commit | GitHub release | Detail |
|---|---|---|---|---|---|---|---|
| `main` | python | 0.24.0 | 0.25.0 | v0.25.0 | b1f464d155879740afe4d7037f9d89437c20cdae | https://github.com/forgel-dev/forgel/releases/tag/v0.25.0 | — |
| `code` | python | 0.16.0 | 0.17.0 | v0.17.0 | d9195ac6c5471ffc5e9e54687400c86d4b4d0a28 | https://github.com/forgel-dev/code/releases/tag/v0.17.0 | — |

## Release audit

- Verdict: pass
- Summary: Audit of release 1 of 4, "Remove task acceptance everywhere in the engine and client" (bounded scope: acceptance removal only; deploy removal, the settings catalog / config, and the Forgel Code command surface belong to later roadmap releases and were not judged). All three tasks of this release are done with passing independent reviews: the engine no longer offers, performs, records or resumes a task-acceptance decision and all legacy acceptance machinery is deleted with old acceptance state left unmigrated, while rework, release approval/rejection gates, reconciliation accept, file-proposal accept/reject and acceptance criteria keep their meaning; Forgel Code removes the accept command and refuses an accept attempt locally with nothing reaching the engine, keeping rework and its remarks. The release record's round-2 concerns are resolved: the declared real-terminal scenario task_accept is no longer weakened — this audit's own run of run_client_terminal_e2e shows it passing with the client's own refusal (non-zero exit, offered commands named, exactly one structured failure, no acceptance outcome), no suggestion entry for /accept, the prompt stating that no offered command matches, Enter sending nothing with the typed text kept in the input, the finished task unchanged with no acceptance record, and same-prompt rework still returning the task; diff:main adds accept_command_not_carried_out / accept_prompt_not_carried_out and unit checks that an engine-side refusal or typed text merely remaining are never read as a client refusal. This audit's runs are all green: main unit 2802 tests exit 0, code unit 1376 tests exit 0, sdk unit 146 tests exit 0, and all eight declared e2e commands exit 0 (self_hosting 1, client 1, session 2, control 3, release_session 61, client_terminal 59, daemon_api 32, planner_gates 14). All six recorded planner questions are answered, and the recorded decisions D-163..D-174 each follow directly from the owner's real request text; no contradiction between decisions was found. Only one minor, non-blocking leftover of internal acceptance wording remains.
- Findings:
- [minor] [code_defect] main: Stale acceptance wording is left in internal, non-user-facing text after the removal: a sentence in the task_review.py module docstring still describes the removed owner confirmation, a template environment comment still mentions acceptance, and the declared control e2e check still labels a task that reached done by review as accepted. — Drop the remaining acceptance wording from the module docstring, the environment template comment and the e2e observation label so the removed acceptance stage leaves no textual trace.
- Gate decision: agree
- Gate reason: The pass is consistent with the recorded evidence: every required check exits 0, the round-2 concern about the weakened task_accept scenario is demonstrably fixed, every in-scope requirement is covered with evidence, and the single recorded leftover is a non-blocking internal wording trace.
- Gate retained findings:
  - [1] Stale acceptance wording is left in internal, non-user-facing text after the removal: a sentence in the task_review.py module docstring still describes the removed owner confirmation, a template environment comment still mentions acceptance, and the declared control e2e check still labels a task that reached done by review as accepted. — The leftover is exactly what the task 0 review and the declared control e2e already record, and it is internal, non-user-facing wording (module docstring sentence, template env comment, e2e observation label) that leaves no acceptance command, action, prompt, help or user documentation surface; the auditor correctly records it as minor with no blocking effect, so the pass stands.
- Gate rejected findings:
- none
- Gate errors named on a re-ask:
- none

## Final versioning

- Versions finalized: True
- Internal alpha versions replaced by the final version:
- `code:forgel_code/__init__.py`: 0.17.0-alpha.1 -> 0.17.0
- `main:pyproject.toml`: 0.25.0-alpha.4 -> 0.25.0
