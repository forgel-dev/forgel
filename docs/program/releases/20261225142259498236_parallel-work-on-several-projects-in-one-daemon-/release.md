# Release 20261225142259498236_parallel-work-on-several-projects-in-one-daemon-

- Project: `forgel-1d2bf685`
- Request: Parallel work on several projects inside one daemon
- Class: minor
- Status: tagged
- Finalized: 2026-12-26T13:33:30+00:00

## Repositories

| Repository | Preset | Base | Version | Tag | Commit | GitHub release | Detail |
|---|---|---|---|---|---|---|---|
| `main` | python | 0.19.0 | 0.20.0 | v0.20.0 | d4fdee3bb9123d2865b36058ab99b5d2156ac592 | — | no API token for a GitHub release: no usable GitHub credentials; GitHub auth request failed: <urlopen error _ssl.c:1063: The handshake operation timed out>; no PAT; no GitHub CLI session |

## Release audit

- Verdict: pass
- Summary: The release "Parallel work on several projects inside one daemon" is complete and verified. The change set handed to this round (main, 8 files: environment/build_sqlite.sh, environment/sqlite_version.py, src/forgel/forwarding.py, src/forgel/process_state.py, src/forgel/project_resolution.py, tests/test_image_sqlite.py, tests/test_supervisor_routing.py, pyproject.toml) is the rework of the earlier audit findings and it closes the blocking one: both container builds now verify the downloaded SQLite source archive against a recorded SHA-256 digest before extracting or compiling it, and a wrong archive fails the build without producing the library, proven by unit tests (a stub download with a tampered archive stops both the pinned and the older variant, plus command-level accept/reject tests). The two concurrency defects it reports as fixed are genuinely fixed and pinned by new tests: a request thread no longer swaps the process-wide sys.stdin (per-request input stream carried in the request view, new _RoutingInput router, tests for isolated and overlapping request inputs), and command project resolution no longer wraps the process streams in redirect_stdout/redirect_stderr (parser messages silenced on the parser itself, test asserting the process streams are never replaced). forward() and _stdin_context() now read the calling thread's input stream instead of the global one, and an absent input degrades to an empty, answer-free stream instead of None. The rest of the release's delivery (per-project worker threads, supervisor routing, storage sessions, SQLite floor, documented API contract) was delivered before this round, is attributed to tasks 0-6 with passed reviews, and is re-verified here by the audit's own runs: unit:1 exit 0 (2636 tests OK, main) and unit:2 exit 0 (1159 tests OK, code), all eight declared end-to-end commands exit 0. The daemon API end-to-end gate (output:e2e:7) runs its 15 scenarios in two orders and shows parallel_projects (two projects at once under the shipped default, a held long command in one project not blocking the other, global operations answered while it is held, one attributed event stream, per-project serialization with cross-project overlap), parallel_invariants (all three owner-question forms, in-flight interruption and step-level preemption confined to the addressed project, the other project undisturbed) and sqlite_version_refusal (a real older library loaded at runtime refused by both the unmodified engine start and the doctor, naming version, minimum and instruction, with a clean refusal, and a compliant library accepted) green in both orders. Scope: the roadmap's three later releases (SDK, Forgel Code on the SDK, new Telegram bot) are outside this release and are neither delivered nor expected here; planned_releases is empty. Ambiguity: no recorded owner question of this release is unanswered or declined (the seven recorded questions are all answered, none of them touch this release's request), and every choice the plan made that the owner did not fix (project limit default, source pin, single checkpointer) follows the owner's own wording ("sensible default", "for example 3.55.0", "for example a single checkpointer") rather than a substituted assumption. No requirement of the audited request is missing and no critical or major finding is recorded; three minor, advisory observations are listed below. Note for the record: the earlier audit round's coverage text still mentions minor open items not touched by this change set (a minor internal contradiction in docs/daemon-api.md and minor storage/runtime teardown items); they stay non-blocking and are not re-raised as work here.
- Findings:
- [minor] [code_defect] main: The new input router reports an absent request input as a terminal while its own description says the opposite. — Bring the class description and the pinned behaviour into line with each other so the two do not contradict; no functional change is requested.
- [minor] [code_defect] main: No evidence in this release shows the recorded SHA-256 digests actually match the official SQLite source archives they name. — When the images are next built against the real archives, confirm the recorded digests are the published ones so a wrong value cannot break the container build.
- [minor] [code_defect] main: SQLite connections are still released by garbage collection rather than closed during the unit suite, including on the daemon and watchdog paths the parallel work now runs concurrently. — Close a project worker's and a request scope's connection deterministically when that scope ends instead of leaving it to the collector.
- Gate decision: agree
- Gate reason: The pass verdict matches the recorded evidence: every required unit and e2e command exited 0, all seven tasks' reviews passed with task 6's documentation judged by review as the rules require, no blocking finding is recorded, and each of the three findings is minor, within the release's scope and supported by the cited recorded evidence.
- Gate retained findings:
  - [1] The new input router reports an absent request input as a terminal while its own description says the opposite. — The recorded diff shows _RoutingInput's docstring promising an absent input is "not a terminal" while isatty() returns True when _target() is None, and the new test pins that same True answer, so the internal contradiction the finding names is real and non-blocking.
  - [2] No evidence in this release shows the recorded SHA-256 digests actually match the official SQLite source archives they name. — The recorded digest values and the new tests show the mechanism (digest decision, file hashing, stub-download build stop) is proven while the recorded SHA-256 values are only checked for shape and self-consistency, so the observation that nothing in the release shows them against the official archives stands; it is advisory and non-blocking.
  - [3] SQLite connections are still released by garbage collection rather than closed during the unit suite, including on the daemon and watchdog paths the parallel work now runs concurrently. — The recorded unit run does emit repeated ResourceWarning: unclosed database at the watchdog connection site on the daemon/watchdog path the parallel work now exercises concurrently, which is the SQLite connection-teardown discipline this release touches; it is minor and carries no action.
- Gate rejected findings:
- none
- Gate errors named on a re-ask:
- none

## Final versioning

- Versions finalized: True
- Internal alpha versions replaced by the final version:
- `main:pyproject.toml`: 0.20.0-alpha.12 -> 0.20.0
