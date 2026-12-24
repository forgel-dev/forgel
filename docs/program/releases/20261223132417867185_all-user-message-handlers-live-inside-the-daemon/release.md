# Release 20261223132417867185_all-user-message-handlers-live-inside-the-daemon

- Project: `forgel-1d2bf685`
- Request: User messages handled inside the daemon: step-level preemption and chat-agent routing
- Class: minor
- Status: failed
- Finalized: 2026-12-24T20:38:04+00:00

## Repositories

| Repository | Preset | Base | Version | Tag | Commit | GitHub release | Detail |
|---|---|---|---|---|---|---|---|
| `main` | python | 0.17.0 | 0.18.0 | v0.18.0 | 6cf79df635865942041b8b9f66ac31c1c94a5e16 | — | branch push failed: push failed (no force-push is attempted): Connection closed by 140.82.121.3 port 22
fatal: Не удалось прочитать из внешнего репозитория.

Удостоверьтесь, что у вас есть необходимые права доступа
и репозиторий существует. |

## Release audit

- Verdict: pass
- Summary: The audited release (User messages handled inside the daemon: step-level preemption and chat-agent routing, including the added requirement to remove hard character truncation of command output) is delivered and verified. All fifteen tasks of the release (0-14) are done with QA and review pass; both unit gates the runtime ran for this audit exit 0 (main engine suite and the client repository suite), and all eight declared end-to-end commands exit 0, including run_release_session_e2e.py (step-boundary pickup, other-agent preemption, task respec, confined replan, roadmap recording in every current-release state, immediate start with no current release), run_control_e2e.py (long_output_reaches_reading_roles with real review and audit tails) and run_planner_gates_native_e2e.py (converted_roles_native_tools). The earlier audit round's failures (the adoption declaration check and the client terminal gate) are resolved: the current run results are green and the record's coverage claims about failing gates are stale and corrected in the matrix below.

The owner's four recorded questions are all answered (q-f651bc460810 selection criteria, q-8399274988fb daemon forwarding/lifecycle, q-f043c429db91 planner gates, q-c0c4bc127209 roadmap recording while a release is current) and the delivered routing behaviour follows them; no ambiguity was closed by an assumption, no owner decision attributed to the owner is missing from the conversation, and the later roadmap releases (HTTP REST daemon API, parallel project work) are out of scope and untouched. Versioning is an internal alpha (0.18.0-alpha.24), which is correct before publication.

Five minor, non-blocking code observations and one stale-record observation are reported; none breaks the product, loses or leaks data, breaks a contract or leaves a required check unverified.
- Findings:
- [minor] [code_defect] main: The watchdog capture now holds every captured chunk of a command's output in process memory until the command ends, with MAX_OUTPUT bounding only the judge sample. — Keep the judge sample bounded as now, but spool the complete output to the capture's temporary log and read it back once at the end so the engine does not hold an unbounded second copy in memory while the command runs.
- [minor] [code_defect] main: CommandOutputStore._resolve accepts absolute paths unchanged and joins relative references without confining them to the store directory, and render() prints that path back as the artifact source. — Resolve references against the store directory and refuse absolute paths and '..' components, so a preserved-output reference can only name an artifact of the store.
- [minor] [code_defect] main: Task reference resolution now falls back to a plain substring search over every task's title, summary, requirements, acceptance, constraints and full specification document. — Keep content-based resolution for descriptive references only, require whole-word/phrase matches, and never fall back to content when the reference is id-shaped; drop the unreachable exact-match list.
- [minor] [code_defect] main: The suggested follow-up request in a recall manifest is built from the first selected step rather than from the requested window start. — Build the suggested request from the requested window (`first`, `size`) so repeating it selects exactly the same steps the offsets were computed on.
- [minor] [code_defect] main: A read_file page whose numbered body already fills one page exceeds the page constant once its header and continuation footer are added, so the working agent receives it re-paged as an overlapping first page and tail page. — Keep the delivered read_file page (header, body and continuation) within one page, or deliver an observation that is already one file page once and whole instead of re-paging it.
- [minor] [process_defect] main: The release record's requirement coverage matrix is stale with respect to the delivered tree and the task list. — The coverage matrix submitted with this audit replaces the stale claims.
- Gate decision: agree
- Gate reason: The pass is consistent with the recorded evidence: both unit suites and all eight declared e2e commands exited 0, all fifteen tasks (0-14) are done with passing review, no blocking finding is recorded, and each requirement is covered with evidence; the six findings are minor, in-scope and supported by the diff.
- Gate retained findings:
  - [1] The watchdog capture now holds every captured chunk of a command's output in process memory until the command ends, with MAX_OUTPUT bounding only the judge sample. — The new _Capture keeps every captured chunk in an unbounded in-memory list while only the judge sample is bounded, so the retained memory grows with output size.
  - [2] CommandOutputStore._resolve accepts absolute paths unchanged and joins relative references without confining them to the store directory, and render() prints that path back as the artifact source. — The store resolves references without confining them to its directory, so an absolute path or '..' reference escapes the command-output store, and render() echoes that resolved path as the source.
  - [3] Task reference resolution now falls back to a plain substring search over every task's title, summary, requirements, acceptance, constraints and full specification document. — Task resolution falls back to a plain casefolded substring search over full task text (including the specification document) with no word boundary or id-shape guard, and the exact-match list inside that fallback can never fire because any title/summary equality was already collected earlier.
  - [4] The suggested follow-up request in a recall manifest is built from the first selected step rather than from the requested window start. — The manifest's suggested recall request is built from the first selected step while the character offsets are computed for the requested window, so the suggestion can select different steps when the window is not aligned.
  - [5] A read_file page whose numbered body already fills one page exceeds the page constant once its header and continuation footer are added, so the working agent receives it re-paged as an overlapping first page and tail page. — A read_file page's body is capped at PAGE_CHARS and then gets a header and continuation footer, so the delivered text can exceed PAGE_CHARS and is re-paged by the agent's observation delivery into an overlapping first and tail page.
  - [6] The release record's requirement coverage matrix is stale with respect to the delivered tree and the task list. — The record's coverage narrative lags the delivered tree and task list, while the authoritative recorded run results are green; the auditor's own matrix restores the correct picture.
- Gate rejected findings:
- none
- Gate errors named on a re-ask:
- none

## Final versioning

- Versions finalized: True
- Internal alpha versions replaced by the final version:
- `main:pyproject.toml`: 0.18.0-alpha.24 -> 0.18.0
