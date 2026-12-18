# Task Review: Document the daemon command surface and lifecycle operations

- Task: `20261218143701_document-the-daemon-command-surface-and-`
- Project: `forgel-1d2bf685`
- Verdict: **PASS**
- Finished: 2026-12-18T16:56:31+00:00

## Summary

This is a documentation-only task; the attributed change rewrites the public engine text so it states the delivered contract for where an operation's outcome is produced. README.md replaces the previous blanket 'every operation other than the lifecycle ones runs in the daemon' bullet with four statements: daemon-served operations are carried out inside the running daemon and the command line only forwards and relays the reply or the reason-carrying failure; a failure is never a silent or partial success; a forwarded command with no daemon running starts one first and completes through it; and the operations that stay direct are named with the reason for each class — the daemon lifecycle operations (with what each of --foreground, --ensure, --status and --stop answers and reports), the pure version and cost reports, and the long-lived chat, telegram, serve and live sessions — plus 'every other engine operation is served by the daemon' and the guarantee that forwarding leaves the operations, arguments and single result a caller reads unchanged. docs/engine-behaviour.md carries the same contract twice (in 'Required behaviour' and in the area's acceptance list) and its table of contents and closing 'no alternative is deferred' sentence were extended accordingly; it also drops the previously stated cross-reference wording that could be read as a blanket rule. The change respects the documentation rules: the volatile detail an existing sentence carried (lock row, five-minute renewal, ten-minute heartbeat) was removed rather than matched, no behaviour was changed, no test reads documentation, and no unrelated or generated file was committed. The small wording change in docs/install.md keeps the installer's daemon-restart statement from reading against the newly documented direct stop/start operations and asserts no new behaviour. Every requirement and acceptance criterion is satisfied by reading the public documents.

## Reviewed Change

The task's own work only, from the files and commits attributed to it; work
other tasks recorded before it or between its commits is not part of it.

- `README.md`
- `docs/engine-behaviour.md`
- `docs/install.md`

## Requirements

- FR-1 / AC-1: daemon-served operations are described as carried out inside the running daemon, with the invoked surface only forwarding and relaying the reply or the reason-carrying failure: pass — README.md and docs/engine-behaviour.md ('Where a command runs') both state this in the same terms; engine-behaviour repeats it in the area acceptance list.
- FR-2 / AC-3: a failed forwarded operation reaches the caller as a failure with its reason, never as a silent or partial success: pass — Stated explicitly in both README.md and docs/engine-behaviour.md; no passage presents a failure as success or partial success.
- FR-3 / AC-2: a forwarded operation arriving with no daemon running starts one first, completes through it, needs no separate start step and yields the same observable outcome: pass — Stated in both documents, including the 'no separate start step' and 'same observable outcome' elements; README's demo section repeats that any forwarded command starts a daemon when none is running.
- FR-4 / AC-4: the daemon lifecycle operations are direct in the invoking process because they control the daemon rather than being served by it: pass — Both documents give the reason verbatim; the lifecycle operations are clearly separated from daemon-served ones.
- FR-5 / AC-5: what each lifecycle operation answers — foreground daemon, background daemon started only when none runs with the started daemon reported, running state with the installed engine copy, and ending the engine's own daemon so one daemon serves the project: pass — README.md enumerates `forgel daemon`, `--ensure` (reports the started daemon / pid), `--status` (running state plus installed engine copy) and `--stop` (the engine's own daemon, one daemon afterwards); engine-behaviour states the same contract and the same reported results.
- FR-6 / AC-4: remaining direct operations and the reason for each class — pure version and cost reports needed before setup that never start a daemon, and long-lived interactive and server sessions: pass — README names `forgel version`, `forgel cost` with the 'before any setup, never start a daemon' reason, and `forgel chat`, `forgel telegram`, `forgel serve`, `forgel live` with the ongoing-connection reason; engine-behaviour describes the same classes and the same four sessions.
- FR-7 / AC-6: a reader can determine for every operation whether it runs directly or is daemon-served, with none left unclassified: pass — The direct set is enumerated, followed by the catch-all 'Every other engine operation is served by the daemon as described above', so the classification is total; it matches the engine's direct set (daemon, version, cost, chat, telegram, serve, live).
- FR-8 / AC-7: what a caller receives in each case — relayed reply or failure, lifecycle's own reported result, pure report value, session's continuous output: pass — README gives each case its own sentence; engine-behaviour states the same, including the session's continuous output for as long as it lasts.
- FR-9 / AC-8: forwarding leaves the caller's view unchanged — operations offered, arguments accepted and single result yielded: pass — Stated in both documents as a distinct guarantee; README's operation list and JSON envelope table are left unchanged.
- FR-10 / FR-11 / AC-9 / AC-10: no blanket claim remains and every public statement agrees: pass — The earlier blanket bullet was replaced in the same task's second commit in both README and engine-behaviour; the 'Where the daemon runs'/'Operations that stay direct' text, the required-behaviour text and the acceptance list say the same thing and do not contradict one another, and docs/install.md's daemon-restart passage was aligned so it does not read against the direct lifecycle operations.
- FR-12 / AC-11 / AC-12: the text matches delivered behaviour, asks for no engine change, and carries no volatile implementation detail; existing volatile detail is removed: pass — No code was changed and no wording asks the engine to change; the existing volatile lock/heartbeat timings in README were removed instead of matched, and no internal structure, timing or runtime bound was added anywhere.
- Rules: documentation-only change with no test that reads documentation, no unrelated or generated file, no weakened or deleted test: pass — Only README.md, docs/engine-behaviour.md and docs/install.md changed; no test was added, removed or weakened, and no temporary or generated artifact was committed. The docs/install.md edit is a one-sentence rewording that removes an apparent contradiction with the newly documented direct stop/start operations rather than a new behaviour.

## Blocking

- none

## Test Removals

- none


